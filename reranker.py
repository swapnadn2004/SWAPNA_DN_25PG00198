from flashrank import Ranker, RerankRequest

ranker = Ranker()

query = "Artificial Intelligence"

passages = [
    {"id": 1, "text": "Infosys invested heavily in Artificial Intelligence."},
    {"id": 2, "text": "Company cafeteria facilities were upgraded."},
    {"id": 3, "text": "Generative AI initiatives expanded significantly."}
]

rerank_request = RerankRequest(
    query=query,
    passages=passages
)

results = ranker.rerank(rerank_request)

for result in results:
    print(result)