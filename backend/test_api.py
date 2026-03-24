from app import create_app
import json

app = create_app()
with app.test_client() as client:
    print('GET /api/algorithms')
    r = client.get('/api/algorithms')
    print('status:', r.status_code)
    try:
        data = r.get_json()
        print('algorithms keys:', list(data.get('algorithms', {}).keys())[:10])
    except Exception as e:
        print('failed to parse JSON:', e)

    print('\nPOST /api/run-algorithm (bubble_sort)')
    r2 = client.post('/api/run-algorithm', json={'algorithm':'bubble_sort','input_data':[5,3,8,1]})
    print('status:', r2.status_code)
    try:
        d2 = r2.get_json()
        print('total_steps:', d2.get('total_steps'))
        states = d2.get('states', [])
        print('first state example:', json.dumps(states[0], indent=2) if states else 'no states')
    except Exception as e:
        print('failed to get bubble_sort response JSON:', e, r2.get_data(as_text=True))

    print('\nPOST /api/run-algorithm (dijkstra sample)')
    nodes = ['A','B','C']
    edges = [('A','B',1), ('B','C',2), ('A','C',4)]
    r3 = client.post('/api/run-algorithm', json={'algorithm':'dijkstra','nodes':nodes,'edges':edges,'start':'A'})
    print('status:', r3.status_code)
    try:
        d3 = r3.get_json()
        if r3.status_code == 200:
            print('total_steps:', d3.get('total_steps'))
            states = d3.get('states', [])
            print('sample state (last):', json.dumps(states[-1], indent=2) if states else 'no states')
        else:
            print('error response:', json.dumps(d3, indent=2))
    except Exception as e:
        print('failed to get dijkstra response JSON:', e, r3.get_data(as_text=True))
