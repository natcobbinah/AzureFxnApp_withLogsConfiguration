# SAMPLE AZURE FUNCTION APP with Logs Configured to Update custom_dimension properties
Often times, errors occur with our Azure trigger functions, when deployed in our Azure Instances. AppInsights, which can be used to see the status of running functions 
supports custom Log Properties, such as Messages, Severity, FunctionName etc, but should incase we want to custom our application to have customLog properties such as 
correlationID which tracks several functions which call each other in succession, we extend the **custom_dimensions** property of OpenTelemetry Azure Logs to have our
customized log format, rendered on AppInsights as Traces, which we can then use KQL queries to query the specific column or records that we want

## TO EDIT
In your local.settings.json, replace APPLICATIONINSIGHTS_CONNECTION_STRING with your AppInsights connection string, so logs are pushed to your Azure Instance

## SAMPLE SCREENSHOT OF CUSTOM_DIMENSIONS added to Logs on AppInsights
<img width="1365" height="767" alt="azure custom" src="https://github.com/user-attachments/assets/cf7df6d4-4c91-433f-9eab-13820e4614da" />

