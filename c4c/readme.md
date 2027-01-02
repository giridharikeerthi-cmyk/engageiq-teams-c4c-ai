The SAP C4C integration is implemented using a custom Appointment action developed in SAP Cloud Application Studio.

The action invokes an external REST web service configured through a communication scenario and communication arrangement.

Implementation steps:

1.Created an external REST web service integration in SAP Cloud Application Studio.
2.Configured the communication scenario and arrangement.
3.Developed a custom Appointment action using ABSL.
4.Constructed a JSON payload containing the Microsoft Teams meeting ID and Microsoft Entra user ID in the action script.
5.Invoked the Python Flask API using WebServiceUtilities.ExecuteRESTService().
6.Received the AI-generated meeting summary.
7.Stored the response in a custom Appointment extension field called meeting summary

The Flask application is hosted locally during development and exposed through an HTTPS endpoint using ngrok. 

Implementation limitation: The current proof of concept uses configured meeting identifiers. Dynamic meeting identification using the C4C CollaborationURL is planned for a future version.
