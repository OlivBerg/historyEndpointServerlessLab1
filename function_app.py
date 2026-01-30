import azure.functions as func
import logging
import json

app = func.FunctionApp()

@app.route(route="GetAnalysisHistory", auth_level=func.AuthLevel.ANONYMOUS)
@app.cosmos_db_input(
    arg_name="documents",
    database_name="lab1severdb",    
    container_name="AnalysisResults",  
    connection="DATABASE_CONNECTION_STRING",
    sql_query="SELECT TOP 10 * FROM c ORDER BY c._ts DESC"
)
def history_endpoint(req: func.HttpRequest, documents: func.DocumentList) -> func.HttpResponse:
    logging.info('History endpoint triggered.')

    if not documents:
        return func.HttpResponse(
            body=json.dumps({"message": "No history found"}),
            mimetype="application/json",
            status_code=404
        )

    logging.info(f"Found {len(documents)} documents.")


    def clean_doc(doc):
        return {
            "id": doc.get('id'),
            "analysis": doc.get('analysis'), 
            "metadata": doc.get('metadata')
        }

    try:
        limit = int(req.params.get('limit', 10))
    except ValueError:
        limit= 10

    results = [clean_doc(doc) for doc in documents][:limit]

    response_payload = {
        "count": len(results), 
        "results": results
    }


    return func.HttpResponse(
        body=json.dumps(response_payload, indent=2),
        mimetype="application/json",
        status_code=200
    )