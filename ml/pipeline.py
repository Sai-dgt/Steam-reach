from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import FunctionTransformer
import numpy as np
from sklearn.preprocessing import OneHotEncoder
from sklearn.feature_selection import VarianceThreshold
from sklearn.compose import ColumnTransformer

def build_process(table):
  
  count_cols=["dev_prior_games","pub_prior_games"]
  fill_cols=["n_languages","self_published"]
  month_cols=["release_month"]
  plain_cols=["platform_mac","platform_linux","n_screenshots","n_movies","has_website","required_age","mature_content","desc_words","numbered_title"]
  rare_check_cols=[n for n in table if n.startswith(("genre_","cat_","lang_"))]
  fill_log_games = Pipeline([
  ("fill",SimpleImputer(strategy="median")), 
  ("log", FunctionTransformer(np.log1p)),
   ])
  fill_games=SimpleImputer(strategy="median")
  month_onehot=OneHotEncoder(drop="first",handle_unknown="ignore")
  drop_threshold= VarianceThreshold(threshold =0.01*0.99 )
  preprocess=ColumnTransformer(
  [
    ("counts", fill_log_games,count_cols),
    ("fill",fill_games,fill_cols),
    ("month",month_onehot,month_cols),
    ("rare", drop_threshold,rare_check_cols),
    ("plain","passthrough",plain_cols)
   ],
    remainder="drop",
  )
  return preprocess
