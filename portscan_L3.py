import socket
import threading

def escanear_puerto(ip, puerto):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        resultado = sock.connect_ex((ip, puerto))
        if resultado == 0:
            try:
                servicio = socket.getservbyport(puerto)
            except:
                servicio = "Desconocido"
            print(f"[+] Puerto abierto: {puerto} ({servicio})")
        sock.close()
    except:
        pass

def verificar_host(ip):
    try:
        socket.gethostbyname(ip)  # Verifica que sea un host valido
        puertos_prueba = [80, 443, 22, 21]  # HTTP, HTTPS, SSH, FTP
        for p in puertos_prueba:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            resultado = sock.connect_ex((ip, p))
            sock.close()
            if resultado == 0:
                return True
        return False
    except socket.gaierror:
        return False

def main():
    ip = input("Ingrese la dirección IP a escanear: ")

    if not verificar_host(ip):
        print("No se pudo acceder al host o no responde en puertos comunes.")
        return

    rango_inicio = int(input("Puerto inicial: "))
    rango_fin = int(input("Puerto final: "))

    hilos = []

    for puerto in range(rango_inicio, rango_fin + 1):
        hilo = threading.Thread(target=escanear_puerto, args=(ip, puerto))
        hilos.append(hilo)
        hilo.start()

    for hilo in hilos:
        hilo.join()

if __name__ == "__main__":
    main()
