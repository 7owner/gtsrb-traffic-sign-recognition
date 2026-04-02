# CORRECTED_APP5_projet_consignes

## Page 1

Reconnaissance d e Panneaux d e Signalisation
La reconnaissance aut omatique de panneaux de signalisation est une composante
essentielle des systèmes avancés d’ aide àla conduite (AD AS) et des véhicules
aut onomes. Ce pr oblème combine des déﬁs liés àla vision par or dinateur (variations
d’ éclair age, angles de vue, occlusions, classiﬁcation d'image / vidéos).
Dans ce pr ojet, on s’ appuier asur le German Traffic Sign Recognition Benchmark
(GTSRB) (disponible aussi sur Kaggle et via pyt or ch - le plus simple), un dataset
contenant plus de des images de panneaux répar ties sur une plusieurs classes de
panneaux.
L ' ensemble du pr ojet ser arendu sous forme de compte rendu ( .pdf ). Les codes
commentés ser ont rendus en annex eau format .ipynb . Pensez àenr egistr er vos
modèles au format .pth (celui que vous implémenter ez et celui que vous aﬃner ez)
au fur et àmesur ede votr epr ojet.
Conseil :
Un point ser aattribué pour la qualité des commentair es dans le code. Le de voir est
àrendr epour le 22/05 (dernièr esemaine de cours)
Partie 1 : Présentation d u jeu d e données
1. Lors de vos diff ér ents tests, vous pouv ez pr endr eun cer tain % de votr ejeu de
données. Cela vous permet de fair eplusieurs tests rapidement.
2. Vous pouv ez vous cr éer un compte Gr ammarly gr atuitement.
3. Un tut opour char ger des données depuis pyt or ch : ici
1. Décriv ez le jeu de données (nombr es d'images, nombr es de classes, etc.).
2. Décriv ez le split du jeu de données.
3. Commentez la qualité des données et décriv ez les pr étr aitements nécessair es
pour résoudr eles éventuels pr oblèmes remar qués (vous implémenter ez les

## Page 2

Partie 2 : Utilisation des méthodes d e reconnaissances d e formes
Partie 3 : Méthode supervisée
Partie 4 : Utiliser u n modèle existant
Dans cette par tie, vous utiliser ez un modèle pr é-entr aîné existant. Vous de vr ez :
solutions).
1. Est-il possible d'utiliser les méthodes de reconnaissances de formes vues lors
des TP 1 ? Explicitez les possibilités et les limites de ce type de méthodes.
2. Si possible, tenter la classiﬁcation de panneaux la plus ﬁne possible avec les
méthodes de reconnaissances de formes. Vous pouv ez pr endr eune sous-par tie
du jeu de données.
1. Conce vez et implémentez un modèle d’ appr entissage super visé de votr echoix.
Vous de vr ez décrir epr écisément l’ ar chitectur edu modèle et les diff ér entes
étapes de sa conception et de son entr aînement.
2. Justiﬁez les choix méthodologiques eff ectués (type de modèle, variables
utilisées, par amètr es, etc.).
3. Les per formances du modèle de vr ont êtr eév aluées et analysées à l’ aide de
métriques appr opriées, notamment la loss et l’ accur acy , qui ser vir ont de base
pour discuter et interpr éter vos résultats.
4. Commentez les err eurs de votr emodèle.
5. Enﬁn, si vous avez réalisé des expérimentations supplémentair es, pr ésentez les
résultats obtenus, notamment sous la forme d’ études d’ ablation permettant
d’ analyser l’impact des diff ér ents composants et/ou par amètr es du modèle.
Info
Lien vers les modèles et poids disponibles sur P yT or ch et sur ker as / tensorﬂow
1. Pr ésentez le modèle choisi, en décriv ant son ar chitectur egénér ale ainsi que les
données sur lesquelles il aété initialement entr aîné. Justiﬁez le choix du modèle.
2. Finetunez votr emodèle en justiﬁant vos choix (par ties du modèle r é-entr aînées,
hyperpar amètr es , adaptation au jeu de données cible, etc.). Si vous avez réalisé

## Page 3

Partie 5 : Conclusion
Dans cette section, vous synthétiser ez les principaux enseignements tir és de votr e
étude. Vous de vr ez notamment :
des expérimentations supplémentair es, pr ésentez les résultats obtenus,
notamment sous la forme d’ études d’ ablation permettant d’ analyser l’impact des
diff ér ents par amètr es ou hyper-par amètr es.
3. Pr ésentez et analysez les per formances du modèle, notamment à l’ aide des
métriques d’ accur acy et de la loss, aﬁn d’ évaluer l’ évolution de l’ appr entissage
4. Commentez les err eurs du modèle utilisé en inf ér ence.
1. Discutez des avantages et des limites des diff ér entes appr oches étudiées au
cours du pr ojet.
2. Pr ésentez toute remar que ou r éﬂexion complémentair e, par ex emple sur les
diﬃcultés rencontr ées, les pistes d’ amélior ation possibles ou les perspectiv es de
tr avail futur .
