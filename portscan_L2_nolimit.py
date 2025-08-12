import socket
import threading

def escanear_puerto(ip, puerto):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        resultado = sock.connect_ex((ip, puerto))
        if resultado == 0:
            print(f"[+] Puerto abierto: {puerto}")
        sock.close()
    except:
        pass

def main():
    ip = input("Ingrese la dirección IP a escanear: ")

    hilos = []

    for puerto in range(0, 65536):
        hilo = threading.Thread(target=escanear_puerto, args=(ip, puerto))
        hilos.append(hilo)
        hilo.start()

    for hilo in hilos:
        hilo.join()

if __name__ == "__main__":
    main()
