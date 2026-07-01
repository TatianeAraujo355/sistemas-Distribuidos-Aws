

import argparse
import os
import re
import sys

import pandas as pd

INVOICE_RE = re.compile(r"^([A-Za-z]*)(\d+)$")


def split_invoice_no(invoice_no: str):
    """Separa prefixo de letra (se houver) da parte numérica do InvoiceNo."""
    s = str(invoice_no).strip()
    m = INVOICE_RE.match(s)
    if not m:
        # Formato inesperado: devolve sem alteração e sem parte numérica
        return s, None
    prefix, digits = m.group(1), m.group(2)
    return prefix, digits


def shift_invoice_no(invoice_no: str, offset: int) -> str:
    prefix, digits = split_invoice_no(invoice_no)
    if digits is None:
        # não combina com o padrão esperado; mantém original
        return invoice_no
    new_num = int(digits) + offset
    return f"{prefix}{new_num}"


def build_replica(df: pd.DataFrame, replica_index: int, invoice_offset: int,
                   shift_customer_id: bool, customer_offset: int) -> pd.DataFrame:
    """Gera uma réplica (cópia transformada) do dataframe original."""
    rep = df.copy()

    if replica_index == 0:
        # réplica 0 = dados originais, sem nenhuma alteração
        return rep

    offset = invoice_offset * replica_index
    rep["InvoiceNo"] = rep["InvoiceNo"].apply(lambda x: shift_invoice_no(x, offset))

    # desloca a data em N anos por réplica (aprox. 365.25 dias/ano)
    rep["InvoiceDate"] = rep["InvoiceDate"] + pd.to_timedelta(
    replica_index, unit="D"
    )

    if shift_customer_id:
        cust_offset = customer_offset * replica_index
        mask = rep["CustomerID"].notna()
        rep.loc[mask, "CustomerID"] = (
            rep.loc[mask, "CustomerID"].astype(float).astype(int) + cust_offset
        )

    return rep


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Caminho do CSV original")
    parser.add_argument("--output-dir", default="./out", help="Diretório de saída")
    parser.add_argument(
        "--scale-factors",
        type=int,
        nargs="+",
        default=[1, 10, 50, 100],
        help="Lista de fatores de escala a gerar (ex: 1 10 50 100)",
    )
    parser.add_argument(
        "--encoding",
        default="latin1",
        help="Encoding do CSV original (o Online Retail da UCI costuma usar latin1)",
    )
    parser.add_argument(
        "--invoice-offset",
        type=int,
        default=600000,
        help="Offset numérico somado ao InvoiceNo por réplica (deve ser maior "
             "que o maior InvoiceNo do dataset original para evitar colisão)",
    )
    parser.add_argument(
        "--shift-customer-id",
        action="store_true",
        help="Se definido, desloca CustomerID por réplica (simula novos clientes). "
             "Por padrão, CustomerID é mantido igual entre réplicas.",
    )
    parser.add_argument(
        "--customer-offset",
        type=int,
        default=100000,
        help="Offset somado ao CustomerID por réplica, se --shift-customer-id ativo",
    )
    args = parser.parse_args()

    if not os.path.isfile(args.input):
        print(f"Erro: arquivo de entrada não encontrado: {args.input}", file=sys.stderr)
        sys.exit(1)

    os.makedirs(args.output_dir, exist_ok=True)

    print(f"Lendo {args.input} ...")
    df = pd.read_csv(args.input, encoding=args.encoding, dtype={"CustomerID": "float64"})
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    n_original = len(df)
    print(f"Dataset original: {n_original:,} linhas")

    # validação simples do offset de invoice em relação ao maior InvoiceNo numérico
    max_digits = max(
        int(split_invoice_no(v)[1]) for v in df["InvoiceNo"] if split_invoice_no(v)[1] is not None
    )
    if args.invoice_offset <= max_digits:
        print(
            f"Aviso: --invoice-offset ({args.invoice_offset}) é menor ou igual ao "
            f"maior InvoiceNo numérico do dataset ({max_digits}). Isso pode causar "
            f"colisão de InvoiceNo entre réplicas. Considere um valor maior.",
            file=sys.stderr,
        )
    for sf in sorted(args.scale_factors):

        out_path = os.path.join(
            args.output_dir,
            f"online_retail_sf{sf}.csv"
        )

        print(f"\nGerando SF={sf} -> {out_path}")

        first_chunk = True
        total_rows = 0

        for i in range(sf):

            rep = build_replica(
                df,
                replica_index=i,
                invoice_offset=args.invoice_offset,
                shift_customer_id=args.shift_customer_id,
                customer_offset=args.customer_offset,
            )

            total_rows += len(rep)

            rep.to_csv(
                out_path,
                mode="w" if first_chunk else "a",
                header=first_chunk,
                index=False
            )

            first_chunk = False

            if (i + 1) % 10 == 0 or (i + 1) == sf:
                print(f"  {i + 1}/{sf} réplicas gravadas")

        print(
            f"SF={sf}: {total_rows:,} linhas "
            f"gravadas em {out_path}"
        )

    print("Concluído.")

if __name__ == "__main__":
    main()