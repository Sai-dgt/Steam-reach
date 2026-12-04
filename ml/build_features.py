import json
import pandas as pd
from bs4 import BeautifulSoup
import re


def get_game_features(appid):
    num_id=str(appid)
    with open(f'data/raw/details/{num_id}.json', encoding='utf-8') as f:
     data = json.load(f)
    
    
    genre_names = []
    for game_genre in data[num_id]['data'].get('genres', []):
        genre_names.append(game_genre['description'])
    



    
    categories_names = []
    for game_category in data[num_id]['data']['categories']:
      if game_category['id'] == 29:
        continue
      categories_names.append(game_category['description'])

    if data[num_id]['data']['platforms']["windows"]==True:
        platform_windows=1
    else:
        platform_windows=0
    if data[num_id]['data']['platforms']["mac"]==True:
        platform_mac=1
    else:
        platform_mac=0
    if data[num_id]['data']['platforms']["linux"]==True:
        platform_linux=1
    else:
        platform_linux=0
    if 'supported_languages' in data[num_id]['data']:
        supp_lang=data[num_id]['data']['supported_languages'].split("<br>")[0].replace("<strong>*</strong>","").split(",")
        languages=[p.strip() for p in supp_lang]
        n_languages=len(languages)
    else:
        languages=[]
        n_languages=None
    n_screenshots=len(data[num_id]['data'].get('screenshots', []))
    n_movies=len(data[num_id]['data'].get('movies', []))

    has_website= int(data[num_id]['data']['website'] is not None)

    required_age=int(data[num_id]['data']['required_age'])
    
    mature_content= int(len(data[num_id]['data']['content_descriptors']['ids']) > 0)
   

     
    if 'developers'  in data[num_id]['data'] and 'publishers'  in data[num_id]['data']:
       
    
        if set(n.lower().strip() for n in data[num_id]['data']['developers'])==set([n.lower().strip() for n in data[num_id]['data']['publishers']]) :
            self_published=1
        else:
            self_published=0
    else:
        self_published=None
    

    desc_words=len(BeautifulSoup(data[num_id]['data']['about_the_game'], 'html.parser').get_text(" ").split())
    if re.search(r"\b([2-9]|II|III|IV|V|VI|VII|VIII|IX|X)($|:| - )", data[num_id]['data']['name']) is not None:
        numbered_title = 1
        
    else:
        numbered_title = 0


    return {
        'appid': int(appid),
        'genre_names': genre_names,
        'categories_names': categories_names,
        'platform_windows': platform_windows,
        'platform_mac': platform_mac,
        'platform_linux': platform_linux,
        'n_languages': n_languages,
        'n_screenshots': n_screenshots,
        'n_movies': n_movies,
        'has_website': has_website,
        'required_age': required_age,
        'mature_content': mature_content,
        'self_published': self_published,
        'desc_words': desc_words,
        'numbered_title': numbered_title,
        'languages': languages
    }


def build_feature_table(elig):
    
    features=[]
    for num in elig['appid']:
        features.append(get_game_features(num))

    feat_df=pd.DataFrame(features)

    merged_feat_df = pd.merge(elig, feat_df, on='appid', how='left')

    merged_feat_df["month"]=pd.to_datetime(merged_feat_df["release_date"]).dt.month
    

    genre_cols=merged_feat_df["genre_names"].str.join("|").str.get_dummies(sep="|")
    genre_cols=genre_cols.add_prefix("genre_")

    cat_cols=merged_feat_df["categories_names"].str.join("|").str.get_dummies(sep="|")
    cat_cols=cat_cols.add_prefix("cat_")

    language_cols=merged_feat_df["languages"].str.join("|").str.get_dummies(sep="|")
    language_cols=language_cols.add_prefix("lang_")

    feat=pd.concat([merged_feat_df,genre_cols,cat_cols,language_cols],axis=1)
    feat=feat.drop(columns=["status","before_release","lifetime","genre_names","categories_names","languages","platform_windows","position"])
    feat=feat.rename(columns={'month': 'release_month'})
    return feat

df = pd.read_csv('data/results.csv')
elig = df[df["status"] == "eligible"].copy() 

res_table=build_feature_table(elig)
res_table.to_csv('data/processed/features.csv', index=False)
print(res_table.shape)