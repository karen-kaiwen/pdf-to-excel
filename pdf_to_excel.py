"""
PDF 表格轉 Excel 工具
每頁 PDF → Excel 中的一個 sheet

使用方式：
  python pdf_to_excel.py input.pdf
  python pdf_to_excel.py input.pdf output.xlsx   # 自訂輸出檔名

安裝套件：
  pip install pdfplumber openpyxl pandas
"""

import sys
import pdfplumber
import pandas as pd
from pathlib import Path


def pdf_to_excel(input_path: str, output_path: str = None):
    input_file = Path(input_path)

    # 若未指定輸出路徑，預設放在同目錄、同檔名
    if output_path is None:
        output_path = input_file.with_suffix(".xlsx")

    print(f"讀取 PDF：{input_file}")

    with pdfplumber.open(input_file) as pdf:
        total_pages = len(pdf.pages)
        print(f"共 {total_pages} 頁")

        # ExcelWriter 用來將多個 DataFrame 寫入同一個 .xlsx 的不同 sheet
        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            for i, page in enumerate(pdf.pages):
                page_num = i + 1
                sheet_name = f"第{page_num}頁"

                # extract_tables() 回傳該頁所有表格的列表
                # 每個表格是 list[list]，即 [列][欄]
                tables = page.extract_tables()

                if not tables:
                    # 該頁沒有表格 → 寫入提示文字，不讓 sheet 空白
                    df = pd.DataFrame([["（此頁無偵測到表格）"]])
                    df.to_excel(writer, sheet_name=sheet_name, index=False, header=False)
                    print(f"  第 {page_num} 頁：無表格")
                    continue

                # 若同一頁有多個表格，垂直堆疊，中間插一列空行分隔
                frames = []
                for t_idx, table in enumerate(tables):
                    if not table:
                        continue

                    # 第一列作為欄位標題；若第一列全為 None 則不當標題
                    header = table[0]
                    rows = table[1:]

                    if all(cell is None for cell in header):
                        # 沒有標題列，全部當資料
                        df = pd.DataFrame(table)
                    else:
                        df = pd.DataFrame(rows, columns=header)

                    frames.append(df)

                    # 多個表格之間加空行
                    if t_idx < len(tables) - 1:
                        spacer = pd.DataFrame([[""] * len(df.columns)], columns=df.columns)
                        frames.append(spacer)

                result_df = pd.concat(frames, ignore_index=True)
                result_df.to_excel(writer, sheet_name=sheet_name, index=False)
                print(f"  第 {page_num} 頁：{len(tables)} 個表格，{len(result_df)} 列資料")

    print(f"\n完成！輸出檔案：{output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法：python pdf_to_excel.py <input.pdf> [output.xlsx]")
        sys.exit(1)

    input_pdf = sys.argv[1]
    output_xlsx = sys.argv[2] if len(sys.argv) >= 3 else None

    pdf_to_excel(input_pdf, output_xlsx)
