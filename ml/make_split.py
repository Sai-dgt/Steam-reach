import pandas as pd
from sklearn.model_selection import train_test_split

ft=pd.read_csv("data/processed/features.csv")
ft=ft.copy()
bins=[-1,9,99,999, float("inf")]
labels=["0 - 9","10 - 99","100 - 999","1000 +"]
ft["band"] = pd.cut(ft["first_year"],bins=bins, labels=labels)


ft["release_date"]=pd.to_datetime(ft["release_date"])

test_ft=ft["release_date"]>="2024-11-01"



ft_train_val=~test_ft.copy()




ft_train,ft_val=train_test_split(ft[ft_train_val], test_size=0.15, stratify=ft[ft_train_val]["band"], random_state=42)


ft_test=ft[test_ft]
ft_test["split"]="test"
ft_train["split"]="train"
ft_val["split"]="dev"

games_feat=pd.concat([ft_train,ft_val,ft_test], axis=0)

games_feat.to_csv("data/processed/dataset.csv",index=False)

print(games_feat["split"].value_counts(),games_feat.shape)