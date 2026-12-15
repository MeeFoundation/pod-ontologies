# Adding a Connector

*2026-12-15. Settles open item Connectors 1, "How a member adds a connector by hand".*

A member adds a connector (`pod:Contacts`, `pod:Browser`) deliberately with a pod's own **Add Connector** action, which sits beside **Add Tool** and is separate from it. It is the only manual route; Lazy Instantiation and the app's own credential flows remain the automatic ones.

- **Separate from Add Tool.** A tool is shared content that reaches every member; a connector stays in the adding member's own `pod:SecretPod`. One dialog offering both would suggest a connector is shared. The Add Tool dialog therefore never offers a connector.
- **Gated by the device.** A connector kind is offered only once its capability is turned on on this device: the address-book module, enabled and permitted, for Contacts; the Elepod browser extension, installed and paired, for Browser. With neither turned on, the action says where to turn them on.
- **Attached per pod.** Turning a capability on attaches it to no pod. A device-level switch alone was rejected because a Browser connection belongs to the pod of one particular site, so the member still has to pick the pod.

Nothing changes in `pod.ttl` or the shapes: `pod:connector` stays 0..N on `pod:SecretPod`. Written into app-behavior.md's [Adding a Connector](../app-behavior.md#adding-a-connector).
