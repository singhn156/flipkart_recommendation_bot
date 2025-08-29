from langchain_astradb import AstraDBVectorStore
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from flipkart.data_converter import DataConverter
from flipkart.config import Config

class DataIngestor:
    def __init__(self):
        self.embedding = HuggingFaceEndpointEmbeddings(model=Config.embeding_model_name,huggingfacehub_api_token=Config.huggingface_api_key)

        self.vstore = AstraDBVectorStore(
            embedding=self.embedding,
            collection_name="flipkart_database",
            api_endpoint=Config.astra_db_api_endpoint,
            token=Config.astra_db_application_token,
            namespace=Config.astra_db_keyspace
        )

    def ingest(self,load_existing=True):
        if load_existing==True:
            return self.vstore
        
        docs = DataConverter("data/flipkart_product_review.csv").convert()

        self.vstore.add_documents(docs)

        return self.vstore
    

# if __name__ == "__main__":
#     ingestor = DataIngestor()
#     ingestor.ingest(load_existing=False)
