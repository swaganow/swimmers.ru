
results = [
    {
        "name": "Иван Петров",
        "distance": 100,
        "stroke": "freestyle",
        "time": 5428
    },
    {
        "name": "Алексей Сидоров",
        "distance": 100,
        "stroke": "freestyle",
        "time": 5291
    },
    {
        "name": "Максим Орлов",
        "distance": 100,
        "stroke": "freestyle",
        "time": 5347
    }
]


for result in results:
    print(f"{result['name']} - {result['time'] / 100}")
