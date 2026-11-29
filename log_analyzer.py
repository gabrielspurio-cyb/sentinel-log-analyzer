from pathlib import Path

LOG_FILE = Path("sample_auth.log")
REPORT_FILE = Path("alert_report.txt")
BRUTE_FORCE_THRESHOLD = 3


def main() -> None:
    if not LOG_FILE.exists():
        print(f"Erro: arquivo de log '{LOG_FILE}' não encontrado.")
        return

    contadores = {
        "LOGIN_FAILED": 0,
        "LOGIN_SUCCESS": 0,
        "DESCONHECIDO": 0,
    }
    falhas_por_ip: dict[str, int] = {}

    with LOG_FILE.open("r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if not linha:
                continue

            ip = "N/A"
            status = "DESCONHECIDO"

            for parte in linha.split():
                if parte.startswith("IP="):
                    ip = parte.split("=", 1)[1]
                elif parte.startswith("STATUS="):
                    status = parte.split("=", 1)[1]

            if status == "LOGIN_FAILED":
                contadores["LOGIN_FAILED"] += 1
                falhas_por_ip[ip] = falhas_por_ip.get(ip, 0) + 1
            elif status == "LOGIN_SUCCESS":
                contadores["LOGIN_SUCCESS"] += 1
            else:
                contadores["DESCONHECIDO"] += 1

    total = sum(contadores.values())

    ips_suspeitos = sorted(
        (
            (ip, qtd)
            for ip, qtd in falhas_por_ip.items()
            if qtd >= BRUTE_FORCE_THRESHOLD
        ),
        key=lambda item: item[1],
        reverse=True,
    )

    linhas_relatorio = [
        "=== RELATÓRIO DE ANÁLISE DE LOGS (SENTINEL) ===",
        f"Arquivo analisado: {LOG_FILE}",
        f"Falhas de login: {contadores['LOGIN_FAILED']}",
        f"Logins bem-sucedidos: {contadores['LOGIN_SUCCESS']}",
        f"Eventos desconhecidos: {contadores['DESCONHECIDO']}",
        f"Total de registros: {total}",
        "",
        "--- DETECÇÃO DE FORÇA BRUTA POR IP ---",
    ]

    if ips_suspeitos:
        for ip, qtd in ips_suspeitos:
            linhas_relatorio.append(
                f"[ALERTA] Possível brute force detectado | IP: {ip} | Falhas: {qtd}"
            )
    else:
        linhas_relatorio.append("Nenhuma atividade suspeita acima do limite.")

    relatorio_final = "\n".join(linhas_relatorio)
    print(relatorio_final)

    REPORT_FILE.write_text(relatorio_final + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
