import pandas as pd

# ===== config =====
DATA_A_PATH = "data300.csv"
DATA_B_PATH = "data300_gemini.csv"
OUTPUT_PATH = "data.csv"

# ===== load data =====
df_a = pd.read_csv(DATA_A_PATH)
df_b = pd.read_csv(DATA_B_PATH)

# sanity check
required_cols = {"id", "source_text", "label"}
assert required_cols.issubset(df_a.columns), "data300.csv columns not correct"
assert required_cols.issubset(df_b.columns), "data300_gemini.csv columns not correct"

# ===== rename for clarity =====
df_a = df_a.rename(columns={
    "source_text": "text_a",
    "label": "source_label"
})

df_b = df_b.rename(columns={
    "source_text": "text_b"
})

# ===== merge by id =====
df = df_a.merge(
    df_b[["id", "text_b"]],
    on="id",
    how="inner"
)

# ===== create new label =====
# convention:
# source_label == 1 -> text_a is hate -> label = 0
# source_label == 0 -> text_b is hate -> label = 1
df["label"] = df["source_label"].apply(lambda x: 0 if x == 1 else 1)

# ===== select final columns =====
df = df[[
    "id",
    "text_a",
    "text_b",
    "label",
    "source_label"
]]

# ===== save =====
df.to_csv(OUTPUT_PATH, index=False, encoding="utf-8-sig")

print(f"Saved mapped dataset to {OUTPUT_PATH}")
print(f"Total rows: {len(df)}")
