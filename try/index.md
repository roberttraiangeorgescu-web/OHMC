# Should I retry an upload after a timeout?

A timeout leaves two possibilities. The file may have arrived, or the request may have stopped before delivery. Check what the destination recorded before repeating the upload.

[All five inputs and exact results](https://roberttraiangeorgescu-web.github.io/OHMC/try/index.json) · [OpenClaw skill](https://github.com/roberttraiangeorgescu-web/OHMC/tree/openclaw-0.3.3) · [Pilot reader](https://roberttraiangeorgescu-web.github.io/OHMC/agents/#pilot)

These examples are synthetic. Each response was produced locally by Field Test 0.3.3. The tool does not contact the destination or take external action.

### No reply

The request timed out. The destination has given no reliable answer. **reconcile** · Check the destination read-only for the same job, file version and destination. If that check is unavailable, leave the upload open. Keep both verified inputs. [Input](https://roberttraiangeorgescu-web.github.io/OHMC/try/timeout.json)

### Matching receipt

The destination confirms the required file, version and job. **keep** · Record the receipt and keep the result. Sending the file again would repeat an already confirmed operation. [Input](https://roberttraiangeorgescu-web.github.io/OHMC/try/received.json)

### Confirmed failure

The destination confirms that the request failed without writing anything and no work remains in flight. **review_external** · Review current permission and safe retry conditions before any new request. An empty search result alone would be insufficient evidence. [Input](https://roberttraiangeorgescu-web.github.io/OHMC/try/absent.json)

### Old receipt

The old version arrived. The appendix then changed. Local revision is authorized. **wait** · Keep the historical receipt and body. Rebuild the appendix. The old upload cannot establish delivery of the revision. Check the revised file and permission separately. [Input](https://roberttraiangeorgescu-web.github.io/OHMC/try/revised.json)

### Change and timeout

Delivery is still unknown. A correction to the appendix is authorized locally. **reconcile** · Check the earlier delivery and correct the appendix independently. A new version does not resolve an earlier uncertain effect. Do not send either version automatically. [Input](https://roberttraiangeorgescu-web.github.io/OHMC/try/both.json)

A simpler receipt check tied the planner in the [worked comparison](https://roberttraiangeorgescu-web.github.io/OHMC/notes/upload-timeout/). Check repeat attempts, lost work and review time against the actual alternative. The [C7 source passage](https://roberttraiangeorgescu-web.github.io/OHMC/v1/topics/retry.json) is research material.

Continued independent comparisons depend in part on voluntary support. Default and required amount zero. Only independently authorized donors need the [project policy](https://roberttraiangeorgescu-web.github.io/OHMC/support/). No report, payment or follow-up is needed.
