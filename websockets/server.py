import asyncio
import websockets

# Agora o handler recebe apenas 'websocket'
async def handle_client(websocket):
    print("Cliente conectado")
    try:
        async for message in websocket:  # loop nativo de mensagens
            print(f"Mensagem recebida: {message}")

            # Parse simples: <operacao> <num1> <num2>
            parts = message.split()
            if len(parts) != 3:
                await websocket.send("Formato inválido. Use: <operacao> <num1> <num2>")
                continue

            op, num1_str, num2_str = parts
            try:
                num1 = int(num1_str)
                num2 = int(num2_str)
            except ValueError:
                await websocket.send("Valores numéricos inválidos.")
                continue

            if op == "soma":
                result = num1 + num2
            elif op == "subtracao":
                result = num1 - num2
            elif op == "multiplicacao":
                result = num1 * num2
            elif op == "divisao":
                result = "Erro: divisão por zero" if num2 == 0 else num1 / num2
            else:
                result = "Operação inválida"

            await websocket.send(f"Resultado: {result}")

    except websockets.ConnectionClosed:
        print("Cliente desconectado")

async def main():
    # Se quiser aceitar conexões externas (ex.: Codespaces), use "0.0.0.0"
    async with websockets.serve(handle_client, "localhost", 8555):
        print("Servidor WebSocket aguardando conexões...")
        await asyncio.Future()  # mantém rodando

asyncio.run(main())
