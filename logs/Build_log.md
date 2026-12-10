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