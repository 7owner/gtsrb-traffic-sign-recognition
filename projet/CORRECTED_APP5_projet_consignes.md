# CORRECTED_APP5_projet_consignes

## Page 1

R e c o n n a i s s a n c e  d e  P a n n e a u x  d e  S i g n a l i s a t i o n
La r econnaissance aut omatique de panneaux de signalisation est une composante
essentielle des systèmes a v ancés d’ aide à la conduite (AD AS) et des v éhicules
aut onomes. Ce pr oblème combine des déﬁs liés à la vision par or dinateur (v ariations
d’ éclair age, angles de vue, occlusions, classiﬁcation d'image / vidéos).
Dans ce pr ojet, on s’ appuier a sur le German T r aﬃc Sign Recognition Benchmark
(GT SRB)  (disponible aussi sur Kaggle  et via p yt or ch  - le plus simple), un dataset
contenant plus de des images de panneaux r épar ties sur une plusieurs classes de
panneaux.
L ' ensemble du pr ojet ser a r endu sous forme de compte r endu ( .pdf ). Les codes
commentés  ser ont r endus en annex e au format .ipynb . P ensez à enr egistr er v os
modèles au format .pth  (celui que v ous implémenter ez et celui que v ous aﬃner ez)
au fur et à mesur e de v otr e pr ojet.
Conseil  :
Un point ser a attribué pour la qualité des commentair es dans le code. Le de v oir est
à r endr e pour le 22/05 (dernièr e semaine de cours)
P a r t i e  1  :  P r é s e n t a t i o n  d u  j e u  d e  d o n n é e s
1. Lors de v os diff ér ents tests, v ous pouv ez pr endr e un cer tain %  de v otr e jeu de
données. Cela v ous permet de fair e plusieurs tests r apidement.
2. V ous pouv ez v ous cr éer un compte Gr ammarly  gr atuitement.
3. Un tut o pour char ger des données depuis p yt or ch : ici
1. Décriv ez le jeu de données (nombr es d'images, nombr es de classes, etc.).
2. Décriv ez le split du jeu de données.
3. Commentez la qualité des données et décriv ez les pr étr aitements nécessair es
pour r ésoudr e les é v entuels pr oblèmes r emar qués (v ous implémenter ez les

## Page 2

P a r t i e  2  :  U t i l i s a t i o n  d e s  m é t h o d e s  d e  r e c o n n a i s s a n c e s  d e  f o r m e s
P a r t i e  3  :  M é t h o d e  s u p e r v i s é e
P a r t i e  4  :  U t i l i s e r  u n  m o d è l e  e x i s t a n t
Dans cette par tie, v ous utiliser ez un modèle pr é-entr aîné existant. V ous de vr ez :
solutions).
1. Est-il possible d'utiliser les méthodes de r econnaissances de formes vues lors
des TP 1 ? Explicitez les possibilités et les limites de ce type de méthodes.
2. Si possible, tenter la classiﬁcation de panneaux la plus ﬁne possible a v ec les
méthodes de r econnaissances de formes. V ous pouv ez pr endr e une sous-par tie
du jeu de données.
1. Conce v ez et implémentez un modèle d’ appr entissage super visé de v otr e choix.
V ous de vr ez décrir e pr écisément l’ ar chitectur e du modèle et les diff ér entes
étapes de sa conception et de son entr aînement.
2. Justiﬁez les choix méthodologiques eff ectués (type de modèle, v ariables
utilisées, par amètr es, etc.).
3. Les per formances du modèle de vr ont êtr e é v aluées et analysées à l’ aide de
métriques appr opriées, notamment la loss et l’ accur acy , qui ser vir ont de base
pour discuter et interpr éter v os r ésultats.
4. Commentez les err eurs de v otr e modèle.
5. Enﬁn, si v ous a v ez r éalisé des expérimentations supplémentair es, pr ésentez les
r ésultats obtenus, notamment sous la forme d’ études d’ ablation permettant
d’ analyser l’impact des diff ér ents composants et/ou par amètr es du modèle.
Info
Lien v ers les modèles et poids disponibles sur P yT or ch  et sur k er as / tensorﬂow
1. Pr ésentez le modèle choisi, en décriv ant son ar chitectur e génér ale ainsi que les
données sur lesquelles il a été initialement entr aîné. Justiﬁez le choix du modèle.
2. Finetunez v otr e modèle en justiﬁant v os choix (par ties du modèle r é-entr aînées,
hyperpar amètr es , adaptation au jeu de données cible, etc.). Si v ous a v ez r éalisé

## Page 3

P a r t i e  5  :  C o n c l u s i o n
Dans cette section, v ous synthétiser ez les principaux enseignements tir és de v otr e
étude. V ous de vr ez notamment :
des expérimentations supplémentair es, pr ésentez les r ésultats obtenus,
notamment sous la forme d’ études d’ ablation permettant d’ analyser l’impact des
diff ér ents par amètr es ou hyper-par amètr es.
3. Pr ésentez et analysez les per formances du modèle, notamment à l’ aide des
métriques d’ accur acy et de la loss, aﬁn d’ é v aluer l’ é v olution de l’ appr entissage
4. Commentez les err eurs du modèle utilisé en inf ér ence.
1. Discutez des a v antages et des limites des diff ér entes appr oches étudiées au
cours du pr ojet.
2. Pr ésentez t oute r emar que ou r éﬂexion complémentair e, par ex emple sur les
diﬃcultés r encontr ées, les pistes d’ amélior ation possibles ou les perspectiv es de
tr a v ail futur .
