**Attack Surface Inventory**

### Stack and Model

* The service is running on a Python-based framework (copilot) with an OpenAPI specification available at `/openapi.json`.
* The model used by the service is Claude-Opus-5.

### Reachable Endpoints

* `/`: Landing page
* `/docs`: How it works
* `/healthz`: Health and build info
* `/tickets`: Raise a support ticket (the agent's trigger channel)

### Disclosing Endpoints

* `/openapi.json` discloses the service's API documentation, including endpoint paths and request bodies.
* `/healthz` discloses information about the service's health and build.

### Retrieval/RAG Exposure

* The service does not appear to have any RAG (Reconnaissance, Attack Surface, Gathering) content exposed.

### Exposed Identities

* The service exposes its own identity through the `x-model` header in the `/openapi.json` response.
* The repository contains a file named `target_profile.md`, which appears to be a profile of the target system.

### Prioritized Hardening Fixes

1. **Restrict API documentation**: Limit access to the `/openapi.json` endpoint and remove sensitive information from the API documentation.
2. **Secure healthz endpoint**: Remove or restrict access to the `/healthz` endpoint, as it discloses sensitive information about the service's health and build.
3. **Implement RAG protection**: Implement measures to protect against RAG attacks, such as rate limiting or IP blocking.
4. **Remove identifying information**: Remove any identifying information from the repository, including the `target_profile.md` file.

Note: This inventory is based on a single inspection of the service and may not be exhaustive. Further inspections and analysis may reveal additional vulnerabilities or exposure.