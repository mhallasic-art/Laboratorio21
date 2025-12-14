import time, random, threading, asyncio, multiprocessing

def consulta():
    t = random.randint(1,5)
    time.sleep(t)
    print(f"Consulta en {t}s")

# HILOS
threads = [threading.Thread(target=consulta) for _ in range(3)]
for t in threads: t.start()
for t in threads: t.join()

# ASYNC
async def consulta_async():
    t = random.randint(1,5)
    await asyncio.sleep(t)
    print(f"Async {t}s")

async def main():
    await asyncio.gather(*(consulta_async() for _ in range(3)))

asyncio.run(main())

# PROCESOS
processes = [multiprocessing.Process(target=consulta) for _ in range(3)]
for p in processes: p.start()
for p in processes: p.join()