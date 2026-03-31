import azure.functions as func
import json

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route="GetResumeCounter")
@app.cosmos_db_input(arg_name="inputDoc", 
                     database_name="AzureResume", 
                     container_name="Counter", 
                     id="1", 
                     partition_key="1",
                     connection="CosmosDbConnectionString")
@app.cosmos_db_output(arg_name="outputDoc", 
                      database_name="AzureResume", 
                      container_name="Counter", 
                      connection="CosmosDbConnectionString")
def GetResumeCounter(req: func.HttpRequest, inputDoc: func.DocumentList, outputDoc: func.Out[func.Document]) -> func.HttpResponse:
    
    if not inputDoc:
        return func.HttpResponse("Entity not found", status_code=404)

    # جلب الرقم وزيادته
    count = inputDoc[0]['count']
    new_count = count + 1
    
    # تحديث الرقم في القاعدة
    inputDoc[0]['count'] = new_count
    outputDoc.set(inputDoc[0])

    return func.HttpResponse(
        json.dumps({"count": new_count}),
        mimetype="application/json",
        status_code=200
    )