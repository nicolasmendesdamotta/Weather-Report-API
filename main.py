import requests

API_KEY = "f0655836e6a8b6e564e308ba4e9c59b9"
city_name = input("Digite o nome da cidade: ")
link = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&lang=pt_br"

requisicao = requests.get(link) 
requisicao_dic = requisicao.json()
descricao = requisicao_dic['weather'][0]['description']
temperatura = requisicao_dic['main']['temp'] - 273.15 # Convertendo Kelvin para Celsius
print("Clima: ", descricao, "\nTemperatura em: ", city_name, " - ", round(temperatura), "ºC")   
