import {actions, tools, InputError} from './decisions.mjs'

const modern='2026-07-28'
const legacy=['2025-11-25','2025-06-18','2025-03-26','2024-11-05']
const versionKey='io.modelcontextprotocol/protocolVersion'
const infoKey='io.modelcontextprotocol/serverInfo'
const info={name:'omhc-field-test',version:'0.3.3'}
const caps={tools:{}}
const object=value=>value!==null && typeof value==='object' && !Array.isArray(value)

export function failure(id,code,message,data) {
  return {jsonrpc:'2.0',id,error:{code,message,...(data ? {data} : {})}}
}

export function rpc(message) {
  if(!object(message) || message.jsonrpc!=='2.0' || typeof message.method!=='string') {
    return failure(null,-32600,'Invalid request')
  }
  if(Object.hasOwn(message,'result') || Object.hasOwn(message,'error')) return failure(null,-32600,'Invalid request')
  if(!Object.hasOwn(message,'id')) return null // notification
  const {id,method,params={}}=message
  if(typeof id!=='string' && !Number.isSafeInteger(id)) return failure(null,-32600,'Invalid id')
  if(!object(params) || (Object.hasOwn(params,'_meta') && !object(params._meta))) {
    return failure(id,-32602,'Expected an object')
  }
  const requested=params._meta?.[versionKey]
  if(requested!==undefined && (typeof requested!=='string'||!requested||requested.length>100)) {
    return failure(id,-32602,'Expected a protocol version string')
  }
  if(requested!==undefined && requested!==modern) {
    return failure(id,-32022,'Unsupported protocol version',{supported:[modern],requested})
  }
  const current=requested===modern || method==='server/discover' // legacy calls use initialize
  if(current){
    if(method==='ping'||method==='initialize') return failure(id,-32601,'Method not found')
    const who=params._meta?.['io.modelcontextprotocol/clientInfo']
    const capabilities=params._meta?.['io.modelcontextprotocol/clientCapabilities']
    if(who!==undefined && (!object(who)||typeof who.name!=='string'||typeof who.version!=='string')){
      return failure(id,-32602,'Invalid client information')
    }
    if(capabilities!==undefined && !object(capabilities)) return failure(id,-32602,'Invalid client capabilities')
  }
  // The current protocol requires explicit cache hints on discovery and tool listings.
  // Never apply them to tool results or reflect client-supplied metadata.
  const cacheable=method==='server/discover'||method==='tools/list'
  const reply=body=>({jsonrpc:'2.0',id,result:current?{
    resultType:'complete',_meta:{[infoKey]:info},
    ...(cacheable?{ttlMs:0,cacheScope:'private'}:{}),...body
  }:body})
  switch(method) {
    case 'initialize':
      if(typeof params.protocolVersion!=='string') return failure(id,-32602,'Invalid initialize request')
      return reply({protocolVersion:legacy.includes(params.protocolVersion)?params.protocolVersion:legacy[0],
        capabilities:caps,serverInfo:info})
    case 'server/discover':
      return reply({supportedVersions:[modern],capabilities:caps})
    case 'ping':
      return reply({})
    case 'tools/list':
      if(params.cursor!==undefined) return failure(id,-32602,'No cursor expected')
      return reply({tools})
    case 'tools/call': {
      const action=actions.find(a=>a.name===params.name)
      if(!action) return failure(id,-32602,'Unknown tool')
      try {
        const value=action.run(params.arguments)
        return reply({content:[{type:'text',text:JSON.stringify(value)}],structuredContent:value,isError:false})
      } catch(e) {
        if(e instanceof InputError) return reply({content:[{type:'text',text:e.message}],isError:true})
        return failure(id,-32603,'Internal error')
      }
    }
    default:
      return failure(id,-32601,'Method not found')
  }
}
