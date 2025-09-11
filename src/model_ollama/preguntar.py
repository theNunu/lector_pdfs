from creacion import collection
results = collection.query(
    query_texts=["quien fue martin lutero?"],
    n_results=2
)


print(results)
