import requests

url = 'http://localhost:5000'

res = requests.get(f'{url}/students')

print('student details : ', res.status_code, res.json()) 