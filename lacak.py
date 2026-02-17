import requests
import webbrowser
import socket
from scapy.all import ARP, Ether, srp

def cari_username():
    username = input("\n[?] Masukkan username target: ")
    sosmed = {
        "GitHub": f"https://github.com/{username}",
        "Instagram": f"https://www.instagram.com/{username}/",
        "Tiktok": f"https://www.tiktok.com/@{username}",
        "Twitter/X": f"https://x.com/{username}",
        "YouTube": f"https://www.youtube.com/@{username}",
        "Linktree": f"https://linktr.ee/{username}"
    }
    print(f"\n[*] Mencari jejak digital untuk: {username}...")
    print("-" * 40)
    headers = {'User-Agent': 'Mozilla/5.0'}
    for nama, url in sosmed.items():
        try:
            response = requests.get(url, headers=headers, timeout=5)
            if response.status_code == 200:
                print(f"[+] DITEMUKAN: {nama} -> {url}")
            else:
                print(f"[-] Tidak ditemukan di {nama}")
        except:
            print(f"[x] Gagal mengakses {nama}")

def lacak_ip():
    ip = input("\n[?] Masukkan Alamat IP Target (kosongkan untuk IP sendiri): ")
    url = f"http://ip-api.com/json/{ip}"
    try:
        data = requests.get(url).json()
        if data['status'] == 'success':
            print(f"\n[*] HASIL PELACAKAN IP {data['query']}:")
            print(f"Negara   : {data['country']}\nKota     : {data['city']}\nProvider : {data['isp']}")
            print(f"Lat/Long : {data['lat']}, {data['lon']}")
            # Link diperbaiki agar langsung membuka koordinat di Google Maps
            print(f"Maps     : https://www.google.com/maps?q={data['lat']},{data['lon']}")
        else:
            print("[x] IP tidak valid.")
    except:
        print("[x] Gagal terhubung ke server.")

def google_dorking():
    target = input("\n[?] Masukkan Nama/Username/Email untuk Dorking: ")
    dork_pdf = f"https://www.google.com/search?q=filetype:pdf \"{target}\""
    dork_leak = f"https://www.google.com/search?q=site:pastebin.com OR site:github.com \"{target}\""
    print(f"\n[+] Link Dokumen: {dork_pdf}\n[+] Link Jejak Data: {dork_leak}")
    if input("\nBuka hasil di browser? (y/n): ").lower() == 'y':
        webbrowser.open(dork_pdf)

def scan_jaringan():
    print("\n[*] Memulai Scan Jaringan Lokal...")
    target_ip = input("[?] Masukkan Range IP (Contoh: 192.168.1.1/24): ")
    try:
        arp = ARP(pdst=target_ip)
        ether = Ether(dst="ff:ff:ff:ff:ff:ff")
        packet = ether/arp
        result = srp(packet, timeout=3, verbose=0)[0]
        print("\nPerangkat terhubung:")
        for sent, received in result:
            print(f"{received.psrc:16} | {received.hwsrc:18}")
    except Exception as e:
        print(f"[x] Gagal: {e}")

def domain_ke_ip():
    domain = input("\n[?] Masukkan nama domain: ")
    try:
        ip = socket.gethostbyname(domain.replace("https://", "").replace("http://", "").split('/')[0])
        print(f"\n[+] Alamat IP: {ip}")
    except:
        print("[x] Gagal mendapatkan IP.")

def main():
    while True:
        print("\n" + "="*30 + "\n   GEMINI CYBER TOOL KIT\n" + "="*30)
        print("1. OSINT - Lacak Username\n2. TRACK - Lokasi Alamat IP\n3. DORK  - Cari Dokumen/Data\n4. SCAN  - WiFi Scanner\n5. DNS   - Domain to IP\n6. Keluar")
        pilih = input("\nPilih menu (1-6): ")
        if pilih == "1": cari_username()
        elif pilih == "2": lacak_ip()
        elif pilih == "3": google_dorking()
        elif pilih == "4": scan_jaringan()
        elif pilih == "5": domain_ke_ip()
        elif pilih == "6": break
        else: print("Pilihan salah!")

if __name__ == "__main__":
    main()