import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65437

# ================= KANG SERVER =================
# Tugasnya nongkrong di background nungguin pesenan
def kang_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Udah buka warung nih di {HOST}:{PORT}. Nungguin pelanggan...")

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Wih ada tamu dari {addr}! Siap melayani!")

            while True:
                data = conn.recv(1024)
                if not data:
                    break

                pesan = data.decode()

                # Kalau client pamit
                if pesan.lower() == "exit":
                    print("\n[SERVER] Yah, si bos pamit. Warung tutup yak!")
                    break

                # Reaksi server pas nerima pesan
                print(f"\n[SERVER] Dapet paketan kata-kata: '{pesan}' (Buset ngetik beginian doang)")
                
                # Server ngasih balasan iseng
                balasan = f"Yaelah bos, pesan '{pesan}' udah keterima aman!"
                conn.sendall(balasan.encode())

        print("[SERVER] Mangkok dicuci, server mati.")


# ================= KANG CLIENT =================
# Tugasnya di depan layar, ngajak ribut server
def kang_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print("[CLIENT] Assalamualaikum, numpang nyambung server!")

        while True:
            pesan = input("\n[KAMU] Mau ngetik apaan bos? (ketik 'exit' buat kabur): ")

            s.sendall(pesan.encode())

            if pesan.lower() == "exit":
                print("[CLIENT] Otw cabut ninggalin server...")
                break

            # Nunggu balasan dari server
            data = s.recv(1024)
            print(f"[SERVER BALES]: {data.decode()}")

        print("[CLIENT] Balik kanan bubar jalan.")


# ================= SUTRADARA (MAIN) =================
print("=== MULAI DRAMA CLIENT-SERVER ===")

# Server disuruh kerja rodi di background (Thread)
server_thread = threading.Thread(target=kang_server)
server_thread.start()

# Kasih napas bentar buat servernya ngopi (1 detik) biar siap nerima tamu
time.sleep(1)

# Client maju ke panggung utama
kang_client()