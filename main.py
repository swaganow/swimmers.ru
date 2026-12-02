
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
        "name": "Дмитрий Волков",
        "distance": 100,
        "stroke": "freestyle",
        "time": None,
        "status": "DNS"
    },
    {
        "name": "Максим Орлов",
        "distance": 100,
        "stroke": "freestyle",
        "time": 5291
    }
]

results_copy = results.copy()
results_copy.sort(key=lambda x: x['time'] if x['time'] is not None else float('inf'))

last_time = None
last_place = None

for place, result in enumerate(results_copy, start=1):
    if result['time'] is None:
        print(f"{result['status']} {result['name']}")
    else:
        if place != 1 and result['time'] == last_time:
            place = last_place        
        
        print(f"{place}. {result['name']} - {result['time'] / 100:.2f}")

        last_time = result['time']
        last_place = place

