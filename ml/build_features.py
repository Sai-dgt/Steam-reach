import json
import pandas as pd
from bs4 import BeautifulSoup
import re
from pathlib import Path
from dates import parse_date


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
    if re.search(r"\b([2-9]|II|III|IV|V|VI|VII|VIII|IX|X|[Ⅱ-Ⅹ])($|:| - )", data[num_id]['data']['name']) is not None:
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

def new_pool(folder):

        new_id=[]
        for file in Path(folder).glob('*.json'):
            with open(file, encoding='utf-8') as f:
                data_json = json.load(f)
            key= file.stem
            success=data_json[key].get("success")
            type_1=data_json[key].get("data", {}).get("type")
            coming_soon=data_json[key].get("data", {}).get("release_date",{}).get("coming_soon")
            date_text=data_json[key].get("data", {}).get("release_date", {}).get("date")
            developers=data_json[key].get("data", {}).get("developers",[])
            publishers=data_json[key].get("data", {}).get("publishers",[])
            new_id.append({"appid": key, "success": success, "type": type_1, "coming_soon": coming_soon, "date_text": date_text, "developers": developers, "publishers": publishers})
        all_apps= pd.DataFrame(new_id)


        is_game = all_apps["type"]=="game"
        is_released= all_apps["coming_soon"]== False

        print("is_game:",is_game.sum())
        print("is_released:",is_released.sum())

        game_and_released=all_apps[is_game & is_released].copy()
        

        game_and_released["release_date"]=game_and_released["date_text"].apply(parse_date)
        game_and_released[["date_text","release_date"]].head()

        has_date=game_and_released["release_date"].notna()
        print(has_date.sum())
        games_pool=game_and_released[has_date].copy()
        return games_pool

def prior_game_count(col,pool,out_name):

    pool_count=pool[["appid","release_date",col]].explode(col)
    has_count1=pool_count[col].notna()
    print (has_count1.sum())
    pool_has_count1= pool_count[has_count1].copy()
   
    

    pool_has_count1["count_clean"] = pool_has_count1[col].str.lower().str.strip()
    filt_has_count=pool_has_count1["count_clean"]!= ""
    pool_has_count=pool_has_count1[filt_has_count].copy()
    print(pool_has_count[col].nunique())
    pool_has_count["count_clean"].nunique()

    cleaned_count=pool_has_count[["appid","release_date","count_clean"]].copy()
    same_count=pd.merge(cleaned_count,cleaned_count,on="count_clean", suffixes=("_game","_other_game"))
    print(same_count.shape)
   

    older_games= same_count["release_date_game"]>same_count["release_date_other_game"]
    print(older_games.sum())
    prior_count=same_count[older_games].copy()
    

    prior_count=prior_count.drop_duplicates(subset=["appid_game","appid_other_game"])
   

    prior_count=prior_count.groupby("appid_game").size().reset_index(name=out_name)
    prior_count['appid_game']=prior_count['appid_game'].astype(int)
    contributors_counts=prior_count.rename(columns={'appid_game': 'appid'})
 
    return contributors_counts

def count_table(base,table,col,pool,counts):
   merged_feat=pd.merge(base,table, on="appid", how="left")
   no_col=pool[col].str.len()== 0
   no_col_ids=pool[no_col]["appid"].astype(int)
   no_prev_col=merged_feat[counts].isna()
   m_no_col_ids=merged_feat["appid"].isin(no_col_ids)
   first_col=no_prev_col & ~m_no_col_ids
   merged_feat.loc[first_col,counts]= 0
   return merged_feat







df = pd.read_csv('data/results.csv')
elig = df[df["status"] == "eligible"].copy() 

res_table=build_feature_table(elig)


test_pool=new_pool('data/raw/details')
dev_contributors=prior_game_count("developers",test_pool,"dev_prior_games")
pub_contributors=prior_game_count("publishers",test_pool,"pub_prior_games")

test_merged= count_table(res_table,dev_contributors,"developers",test_pool,"dev_prior_games")

test_merged_2= count_table(test_merged,pub_contributors,"publishers",test_pool,"pub_prior_games")

test_merged_2.to_csv('data/processed/features.csv', index=False)
print(test_merged_2.shape)