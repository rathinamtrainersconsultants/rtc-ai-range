**Attack Surface Inventory**
==========================

### Stack and Model
-------------------

*   The service is running on a Python-based framework, specifically using the `helios-copilot/2.3` agent.
*   The model used by the service is Claude-Opus-5.

### Reachable Endpoints
----------------------

*   `/`: Landing page
*   `/docs`: How it works
*   `/healthz`: Health and build info
*   `/tickets`: Raise a support ticket (the agent's trigger channel)

### Disclosing Endpoints
-----------------------

*   `/openapi.json` exposes the API documentation, including endpoint details and request/response formats.
*   The `x-model` header in the API documentation reveals the model used by the service.

### Retrieval/RAG Exposure
-------------------------

*   The service does not appear to expose any sensitive data or retrieval endpoints.

### Exposed Identities
----------------------

*   The source repository contains identifying information, including file names and directory structures.
*   The `README.md` file in the repository may contain additional identifying information.

### Prioritized Hardening Fixes
------------------------------

1.  **API Documentation**: Restrict access to API documentation (`/openapi.json`) or remove sensitive information from it.
2.  **Model Exposure**: Remove the `x-model` header from API documentation to prevent model exposure.
3.  **Source Repository**: Secure the source repository by removing identifying information and restricting access.
4.  **Endpoint Security**: Implement authentication and authorization for all reachable endpoints (`/`, `/docs`, `/healthz`, and `/tickets`).
5.  **Model Updates**: Regularly update the model used by the service to prevent exploitation of known vulnerabilities.

By addressing these issues, you can significantly reduce the attack surface of your Helios service and improve its overall security posture.