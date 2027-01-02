The SAP C4C integration is implemented using a custom Appointment action developed in SAP Cloud Application Studio.

The action invokes an external REST web service configured through a communication scenario and communication arrangement.

Implementation steps:

Created an external REST web service integration in SAP Cloud Application Studio.
Configured the communication scenario and arrangement.
Developed a custom Appointment action using ABSL.
Constructed a JSON payload containing the Microsoft Teams meeting ID and Microsoft Entra user ID.
Invoked the Python Flask API using WebServiceUtilities.ExecuteRESTService().
Received the AI-generated meeting summary.
Stored the response in a custom Appointment extension field.

The Flask application is hosted locally during development and exposed through an HTTPS endpoint using ngrok.
