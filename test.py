from gigachat import GigaChat

# Твой Authorization Key из личного кабинета Сбера
AUTH_KEY = "MDE5ZGZjNTctNTM1Yi03OWNiLWJiM2MtNWQ5ZmE2NTk3NTgxOjhjZTI0YTZmLWE3NzItNDQ5MC05YTBiLTEzYzdhNjBlZjE4Mg=="

def get_ai_response(prompt):
    try:
        # Подключаемся к GigaChat
        # verify_ssl_certs=False нужен, чтобы избежать ошибок сертификатов в некоторых сетях
        with GigaChat(credentials=AUTH_KEY, model="GigaChat-2", verify_ssl_certs=False) as giga:
            response = giga.chat(prompt)
            return response.choices[0].message.content
    except Exception as e:
        return f"Ошибка: {str(e)}"

if __name__ == "__main__":
    print(" ИИ-Ассистент (GigaChat) запущен. Введите 'выход' для завершения.")
    
    while True:
        user_input = input("\nВы: ")
        
        if user_input.lower() in ['выход', 'exit', 'quit']:
            break
            
        if not user_input.strip():
            continue
            
        print("ИИ: ", end="", flush=True)
        answer = get_ai_response(user_input)
        print(answer)