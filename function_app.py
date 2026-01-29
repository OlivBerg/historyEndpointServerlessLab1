import logging
import azure.functions as func

app = func.FunctionApp()

@app.function_name(name="historyEndpoint")
@app.cosmos_db_trigger(arg_name="documents", 
                       connection="CONNECTION_SETTING",
                       database_name="DB_NAME", 
                       container_name="CONTAINER_NAME", 
                       lease_container_name="leases",
                       create_lease_container_if_not_exists="true")
def test_function(documents: func.DocumentList) -> str:
    if documents:
        logging.info('Document id: %s', documents[0]['id'])