Date | Topic          | Decision     |  Reason
| --- | --- | --- | --|
24/11/2026 |Freezing the data|data frozen at 15,000 eligible games|Noticing any unintended change in the data
26/11/2026|results.csv hashing|SHA256 of data/results.csv=          B22A6407306D7418CB60D74F4D3907978A6E4B53BDDEB7D43B5B68A8661FA394|Noticing any unintended change in the data
27/11/2026|Band counts|7,504/5,335/1,664/497|Reference count for label check 
01/12/2026|Adding features|Adding all the languages names, the number of games released by the publisher before the said game,whether a game has mature content, whether a game looks like a sequel|Those features are relevant because they pass the leakage rule and can  impact the number of reviews.
01/12/2026|Adding group permutations|Adding group permutations for languages(with n_languages),genres and categories|This will allow to better analyze their impact on the number of reviews
04/12/2026|writing build_features.py|Missing values left missing,platform windows dropped,columns dropped,category 29 skipped,numbered_title rule created,release_month comes from results.csv|missing values are useful data,almost all the games are on the windows platform which makes this feature meaningless,position and status don't display usable information and waste space while before_release and lifetime   don't pass the leakage rule shouldn't be used,Trading cards are steam generated they are not made vy developers ,using 2-9 and II-X allows flagging most sequels while limiting the number of false positive ,using results.csv prevents checking each game individually
10/12/2026|Pool definition|all collectable apps that are games released with a parseable date are counted,(39,114 games)|This allows to count the total number of games developed or published by the same developers and publishers in the collected pool
10/12/2026|"Prior" definition|"Prior"before release date.The counts records games with at least one developer or publisher being the same after cleaning the names (lowercase,trimmed)|This allows to count the number of games developed or published by the same developers and publishers before a distinct game within the whole pool of games collected in accordance with the leakage rule
10/12/2026|"Blank names('')" removed|Removed blank names before pairing|Avoid unrelated games being paired with an empty name
10/12/2026|0 vs NaN|A first game scores 0 and NaN in the absence of developer or publisher(10/37) consistent with self_published|avoid mixing up first games and games with no developer or publisher
10/12/2026|Spot-check|5 games checked against Steam (counts ≤ Steam's,as expected),plus the 118-pair check for Knight Cats|Verifies that script functions as intended
11/12/2026|Test window definition|games from 01/11/2024 until 31/10/2025 have been chosen for the test set|choosing the most recent games for the test set allows the evaluation to be more realistic on newer games which is why The model is tested on games released after the model has been trained.31/10/2025 is the last date with a complete first year before the freeze,also 112 games with 1,000+ clears the 100 bar.
11/12/2026|choosing training and dev sets parameters|85/15 stratified seed 42,split once have been chosen.Not tuned|test has been chosen by date and these set up allows for  the training set to get sufficient data for the rare band while still getting 58 hits for a stable macro F1 for dev.80/20 would have also been a possibility.minor differences on 1,000+ recall are noise with 58 hits
11/12/2026|dataset.csv creation|the final features table has been saved in the dataset.csv file|putting in effect a one script per file rule makes it easier to change scripts if needed without having unrelated file modified.
22/12/2026|spot-check|A sample of 20 games flagged as sequels and 20 games not flagged|a sample of flagged games allows a manual check to confirm that they are indeed sequels.Train only as with a "seed 42" .Result 20/20 were sequels.The same check with games not flagged allows to check false negative.Result: 3 false negative out of 20
22/12/2026|build_features.py modification|Addition of games containing([Ⅱ-Ⅹ]) to the list of sequels|Games containing these characters are now considered to be sequel ,as sequel titles sometimes use these characters.Games with years or dash are not considered sequels as there are more first games with years or dash than sequels and changing the rule would flag too many false positives.  
23/12/2026|Fill rule|In the train set ,in dev_prior_games,pub_prior_games,n_languages and self_published,the median has been calculated and then used to fill missing values in all sets|the median have been chosen over the mean as few publishers have hundreds of games.
23/12/2026|Rare column rule through Variancethreshold|Removes columns under a threshold of 0.0099.Refits by itself when retraining on train+dev.|Columns under the 1% threshold or over 99% too rare or too populated to make a significant difference


**Freeze counts**
- 55,679 apps checked 0 failed
- 1_not_game: 1
- 1_unavailable: 70
- 2_coming_soon: 16483
- 2_date_unparseable: 11
- 3_outside_window: 17643
- 4_early_access: 2031
- 5_free_to_play: 3082
- 6_no_price: 43
- 7_prior_early_access: 1315    

**Limitations**
- Installments above 9 / X that numbered_title misses;
- Early-access date caveat;
- Undercount from the ~28% sample.

**Rows and band shares of each split**
	rows	0–9	10–99	100–999	1,000+
- train: rows:9,377	0-9 : 4,642 (49.5 %) 10-99:3,350 (35.7 %)	100-999:1,058 (11.3 %)  1,000+:	327 (3.5 %)
- dev:	 rows:1,655	0-9 :819 (49.5 %)	 10-99:591 (35.7 %)	100-999:187 (11.3 %)	1,000+:58 (3.5 %)
- test:	 rows:3,968	0-9 :2,043 (51.5 %)	 10-99:1,394 (35.1 %)	100-999:419 (10.6 %)	1,000+:112 (2.8 %)