# EngageIQ | AI-Powered Meeting Intelligence for SAP Cloud for Customer

### Transforming Microsoft Teams Conversations into Actionable CRM Intelligence Using Generative AI

**Technologies:** SAP Cloud for Customer (C4C) | SAP Cloud Application Studio | ABSL | Microsoft Graph API | Microsoft Teams | Python | Flask | Ollama | Qwen 2.5 | ngrok | REST APIs

## 1. Project Overview

EngageIQ is an AI-powered meeting intelligence solution designed to integrate Microsoft Teams meeting transcripts with SAP Cloud for Customer (SAP C4C).

The solution demonstrates how Generative AI can enhance CRM processes by automatically retrieving meeting transcripts, generating structured summaries, and making meeting insights available within SAP C4C appointment records.

The integration uses a Python Flask REST API, Microsoft Graph API, and the locally hosted Qwen 2.5 language model through Ollama.

SAP C4C initiates the integration through a custom external web service developed using SAP Cloud Application Studio. During development, ngrok provides a public HTTPS endpoint that securely forwards requests to the locally running Flask application.

The project demonstrates the integration of enterprise CRM applications with external AI services without requiring a paid cloud-based LLM API.

## 2. Business Problem

Customer-facing sales representatives regularly conduct meetings through Microsoft Teams to discuss:

- Customer requirements and expectations
- Product demonstrations
- Pricing and commercial negotiations
- Implementation timelines
- Customer concerns and potential risks
- Follow-up activities and commitments

Although these discussions contain valuable business information, recording the relevant details in CRM systems often requires manual effort.

This creates several challenges:

- Important customer information may not be captured consistently.
- Sales representatives spend additional time preparing meeting notes.
- Follow-up commitments may be overlooked.
- Account managers may lack visibility into recent customer discussions.
- Meeting knowledge remains disconnected from structured CRM records.

### Proposed Solution

EngageIQ addresses these challenges by integrating Microsoft Teams transcripts with SAP C4C and using Generative AI to extract business-relevant information.

The objective is to make customer meeting intelligence available directly within the CRM application.

## 3. Solution Architecture

The solution consists of five major components.

### SAP Cloud for Customer

Acts as the CRM application and initiates the external integration.

### SAP Cloud Application Studio

Used to develop the external web service integration and custom ABSL logic required to communicate with the Flask application.

### ngrok

Provides an HTTPS endpoint for accessing the locally hosted Flask application during development and proof-of-concept testing.

### Microsoft Graph API

Provides authenticated access to Microsoft Teams online meeting resources and available transcripts.

### Ollama and Qwen 2.5

Process the retrieved transcript locally and generate structured meeting summaries.

### Integration Flow

```text
SAP Cloud for Customer
        |
        | Custom Action / ABSL
        |
        v
External Web Service Integration
(SAP Cloud Application Studio)
        |
        | HTTPS Request
        |
        v
ngrok HTTPS Endpoint
        |
        | Secure Tunnel
        |
        v
Python Flask REST API
        |
        | OAuth 2.0 Authentication
        |
        v
Microsoft Entra ID
        |
        v
Microsoft Graph API
        |
        v
Microsoft Teams Meeting
        |
        v
Meeting Transcript (VTT)
        |
        v
Transcript Processing
        |
        v
Ollama - Qwen 2.5:7B
        |
        v
AI-Generated Meeting Summary
        |
        v
SAP Cloud for Customer
        |
        v
Appointment Custom Field
```

**Note:** The proof of concept uses separate Microsoft 365 and SAP C4C environments. The tested Graph integration identifies meetings using their Graph online meeting IDs. Automatic meeting identification through C4C's CollaborationURL is a planned enhancement.

## 4. Key Features

### Microsoft Teams Transcript Retrieval

- Microsoft Graph API integration
- OAuth 2.0 client credentials authentication
- Online meeting identification
- Transcript metadata retrieval
- VTT transcript content retrieval

### AI-Powered Meeting Summarization

- Local LLM inference using Ollama
- Qwen 2.5:7B model
- Structured JSON output
- Business-focused meeting summaries
- Customer requirements extraction
- Action item identification
- Risk identification
- Next-step recommendations

### SAP C4C Integration

- External web service integration developed using SAP Cloud Application Studio
- ABSL-based external service invocation
- Communication scenario and arrangement configuration
- REST API communication with Flask
- AI-generated summary stored in an appointment extension field

### Local AI Processing

The project uses Ollama to execute the language model locally.

This provides:

- No per-token inference charges
- Control over the local AI execution environment
- Flexibility to replace the underlying language model
- Reduced dependency on external commercial LLM APIs

## 5. Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| CRM | SAP Cloud for Customer | Appointment and customer information |
| SAP Development | Cloud Application Studio | Custom integration development |
| SAP Business Logic | ABSL | External web service invocation |
| API Framework | Python Flask | REST API orchestration |
| Authentication | Microsoft Entra ID | OAuth 2.0 authentication |
| Meeting Integration | Microsoft Graph API | Meeting and transcript retrieval |
| Collaboration | Microsoft Teams | Meeting transcript source |
| LLM Runtime | Ollama | Local model execution |
| Language Model | Qwen 2.5:7B | Transcript summarization |
| Development Connectivity | ngrok | HTTPS tunneling to local Flask API |
| API Testing | Postman | REST API validation |

## 6. End-to-End Processing

### Step 1: SAP C4C Initiates the Integration

An external web service integration is configured in SAP Cloud for Customer using SAP Cloud Application Studio.

Custom ABSL logic invokes the external REST service.

The integration is designed to support meeting-related processing initiated from C4C appointments.

### Step 2: Request Forwarding Through ngrok

During development, Flask runs locally on port 5000.

```text
http://127.0.0.1:5000
```

ngrok exposes the application through a public HTTPS endpoint.

For example:

```text
https://your-domain.ngrok-free.app
```

The request is forwarded to the Flask endpoint:

```http
POST /summarizeMeeting
```

ngrok is used for proof-of-concept connectivity and is not intended to represent the final production hosting architecture.

### Step 3: Microsoft Graph Authentication

The Flask application authenticates with Microsoft Entra ID using the OAuth 2.0 client credentials flow.

The application obtains an access token for Microsoft Graph.

Required permissions depend on the selected Graph APIs and authorization model.

For this proof of concept, the integration uses application permissions for online meeting and transcript access.

A Teams application access policy is configured to authorize the application to access supported meeting resources.

### Step 4: Retrieve Meeting Transcript

Microsoft Graph is used to retrieve the online meeting transcript.

The application:

1. Identifies the online meeting.
2. Retrieves the available transcript metadata.
3. Obtains the transcript content URL.
4. Downloads the transcript in VTT format.

### Step 5: Process the Transcript

The downloaded VTT content is processed to remove unnecessary formatting and timestamps.

The cleaned transcript is prepared for language model processing.

### Step 6: Generate AI Summary

The cleaned transcript is submitted to Qwen 2.5 through Ollama.

The model is instructed to return structured JSON containing:

```json
{
  "meeting_summary": "",
  "customer_requirements": [],
  "action_items": [],
  "risks": [],
  "next_steps": []
}
```

This structure enables downstream CRM integration.

### Step 7: Update SAP C4C

The AI-generated summary is made available to SAP C4C through the external web service integration.

The summary is stored in a custom extension field on the corresponding appointment.

This allows business users to access AI-generated meeting information directly from the CRM appointment.

## 7. API Details

### Endpoint

```http
POST /summarizeMeeting
```

### Request

The current Flask implementation accepts:

```json
{
  "user_id": "MICROSOFT_ENTRA_USER_ID",
  "meeting_id": "GRAPH_ONLINE_MEETING_ID"
}
```

### Response

Illustrative response:

```json
{
  "status": "SUCCESS",
  "summary": {
    "meeting_summary": "The customer discussed implementation requirements and project timelines.",
    "customer_requirements": [
      "Implementation timeline",
      "Commercial proposal"
    ],
    "action_items": [
      "Prepare implementation proposal",
      "Share estimated delivery timeline"
    ],
    "risks": [
      "Budget approval pending"
    ],
    "next_steps": [
      "Schedule a follow-up discussion"
    ]
  }
}
```

*The example above uses fictional meeting information.*

## 8. Local Setup

### Prerequisites

- Python 3.10 or later
- Microsoft 365 tenant with Teams
- Microsoft Entra ID application registration
- Microsoft Graph permissions
- Teams transcript API access
- Ollama
- Qwen 2.5:7B
- ngrok for C4C-to-local connectivity

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/engageiq-teams-c4c-ai.git

cd engageiq-teams-c4c-ai
```

Replace `YOUR_USERNAME` with your GitHub username.

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
TENANT_ID=your_tenant_id
CLIENT_ID=your_client_id
CLIENT_SECRET=your_client_secret
```

Never commit actual credentials to GitHub.

### Download the LLM

```bash
ollama pull qwen2.5:7b
```

Ensure Ollama is running.

### Start Flask

```bash
python app.py
```

The application starts locally on:

```text
http://127.0.0.1:5000
```

### Start ngrok

In another terminal:

```bash
ngrok http 5000
```

Use the generated HTTPS endpoint to configure the external web service in SAP C4C.

Before enabling remote access, protect the Flask endpoint with appropriate authentication and authorization.

## 9. SAP C4C External Web Service Configuration

The SAP integration is developed using SAP Cloud Application Studio.

The implementation involves:

1. Creating an external web service integration.
2. Configuring the outbound communication scenario.
3. Creating the communication arrangement.
4. Configuring the external HTTPS endpoint.
5. Implementing ABSL logic to invoke the external service.
6. Processing the response and storing the generated summary in the appointment extension field.

### Example Configuration

| Configuration | Value |
|---|---|
| Service Type | REST |
| HTTP Method | POST |
| Protocol | HTTPS |
| Host | ngrok HTTPS hostname |
| Port | 443 |
| Resource Path | `/summarizeMeeting` |
| Content Type | `application/json` |

The actual communication arrangement and authentication configuration depend on the target SAP C4C environment.

## 10. Implementation Challenges

Several technical challenges were addressed during development.

### Microsoft Graph Authorization

Configured application permissions and Microsoft Teams application access policies to enable meeting resource access.

### Transcript API Access

Resolved tenant-level transcript access restrictions and configured the necessary Teams settings.

### Transcript Content Format

Implemented VTT transcript retrieval and processing.

### Flask Integration

Developed and tested a Flask REST endpoint using Postman.

### SAP C4C Connectivity

Used ngrok to establish HTTPS connectivity between the cloud-hosted SAP C4C environment and the locally hosted Flask application.

### AI Integration

Integrated Ollama and Qwen 2.5 for local transcript summarization and structured JSON generation.

## 11. Current Implementation Status

| Capability | Status |
|---|---|
| Microsoft Entra ID authentication | Implemented |
| Microsoft Graph meeting retrieval | Implemented |
| Teams transcript retrieval | Implemented |
| VTT processing | Implemented |
| Ollama integration | Implemented |
| AI-generated JSON summaries | Implemented |
| Flask REST API | Implemented |
| SAP C4C external web service integration | Implemented |
| Summary stored in C4C appointment | Implemented |
| CollaborationURL-based meeting identification | Planned |
| Automated post-meeting processing | Planned |
| Account-level meeting intelligence | Planned |

**Environment limitation:** Microsoft 365 and SAP C4C are hosted in separate organizational environments. Therefore, automatic groupware synchronization and CollaborationURL-based meeting identification have not yet been validated end to end.

## 12. Future Enhancements

### Automated Meeting Processing

Trigger the integration after meeting completion using SAP C4C workflow automation.

### CollaborationURL Integration

Use the Teams meeting URL available in the C4C appointment to identify the corresponding online meeting through Microsoft Graph.

### Account-Level Meeting Intelligence

Display information from the latest customer meeting directly on the associated SAP C4C account.

### Opportunity Risk Intelligence

Combine structured SAP C4C opportunity data with AI-generated meeting insights to identify potential sales risks.

For example, detect discrepancies between customer commitments discussed during meetings and opportunity information maintained in CRM.

### Production Deployment

Replace the development tunnel with a securely deployed API service.

Introduce:

- API authentication and authorization
- Centralized logging
- Retry mechanisms
- Duplicate-processing prevention
- AI output validation
- Monitoring and error handling

## 13. Security and Privacy

This project is intended as a technical proof of concept.

The following precautions are recommended:

- Store credentials securely using environment variables or a secrets manager.
- Never commit API keys, client secrets, or access tokens.
- Use synthetic or authorized meeting data for demonstrations.
- Protect external API endpoints using authentication.
- Restrict Microsoft Graph permissions according to least-privilege principles.
- Ensure appropriate consent and authorization for meeting transcript processing.
- Avoid exposing confidential customer information through logs or public repositories.

The local Flask development server and ngrok tunnel are intended for controlled testing rather than production deployment.

## 14. Business Value

EngageIQ demonstrates how Generative AI can be integrated into enterprise CRM workflows to:

- Reduce manual meeting documentation.
- Improve the consistency of customer interaction records.
- Capture customer requirements and follow-up activities.
- Make meeting insights accessible within SAP C4C.
- Establish a foundation for future account-level and opportunity-level intelligence.

These are intended business benefits. Quantitative improvements in productivity or sales performance have not yet been measured.

## 15. Disclaimer

This project is an independent proof of concept developed for technical learning and demonstration purposes.

It is not an official SAP or Microsoft product.

SAP, Microsoft Teams, Microsoft Graph, and other referenced product names are trademarks of their respective owners.

The implementation should be reviewed for security, licensing, privacy, and organizational compliance requirements before use in a production environment.
