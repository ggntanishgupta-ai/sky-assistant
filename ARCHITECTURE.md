# SKY hybrid architecture

```text
                 SKY Shared Core (cloud or trusted home server)
             routing • authentication • shared memory • model gateway
                         /                       \
             Windows desktop client         Android mobile client
             local tools + UI                mobile UI + permissions
                         \                       /
                     SKY-FM model family + evaluation pipeline
```

Hybrid placement:
- Cloud: larger model training, larger-model inference, shared coordination when the user opts in.
- Laptop: desktop UI, approved automation, local storage, optional small-model inference.
- Phone: voice/UI, camera and mobile features only after explicit Android permissions; optional compact on-device model.

The initial scaffold intentionally uses a preview-only API. Before real cross-device operation, implement authenticated pairing, TLS, short-lived tokens, explicit device consent, request signing, rate limits, audit logs, and a user-visible emergency stop. Never expose the development server directly to the public internet.
