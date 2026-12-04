# E-Cantine — modèle de prédiction IA et tableau de bord

Simulation financière sur 5 ans du business plan d'E-Cantine, une plateforme de livraison de repas à Dakar : courbe de croissance, six flux de revenus, coûts, indicateurs (VAN, TRI) et 1 000 simulations Monte Carlo, dans un tableau de bord Streamlit à 9 onglets. Projet réalisé à l'ISM Dakar, 2026.

![Vue d'ensemble du tableau de bord](docs/vue-ensemble.png)

![Simulations Monte Carlo](docs/monte-carlo.png)

Tableau de bord en ligne : <https://ecantine-dash.streamlit.app/> (mis en veille après une période d'inactivité ; un clic le réveille).

## Ce que fait le projet

- Simule l'**audience mensuelle** (utilisateurs actifs, « MAU ») sur 60 mois selon trois scénarios : pessimiste, central, optimiste.
- Calcule **six flux de revenus** mensuels : frais de livraison, commission dégressive, abonnements restaurants, vitrine, livraisons propres, offres B2B.
- Chiffre **sept postes de coûts** (salaires, marketing, technique, opérations, flotte de motos, formation et suivi des livreurs).
- Produit les indicateurs financiers : **VAN** (taux 15 %), **TRI**, indice de profitabilité et seuil de rentabilité.
- Mesure l'incertitude par **1 000 simulations Monte Carlo** (distributions P10 / P50 / P90 du chiffre d'affaires An 5 et de la VAN).
- S'appuie sur des données de terrain collectées à Dakar : 100 clients, 23 livreurs, 8 restaurants, plus une comparaison de concurrents.

## Modèle

`predict.py` fait tourner le modèle en trois étapes et exporte le résultat dans `outputs/results.json`.

1. **Croissance : courbe S logistique.** Calée sur Chowdeck (Nigeria) multiplié par un facteur Dakar de 0,238 (population, pouvoir d'achat, pénétration mobile).

   | Scénario | Plateau (L) | Vitesse (k) | Inflexion (t0) |
   |---|---|---|---|
   | Pessimiste | 40 000 | 0,05 | mois 50 |
   | **Central** | **60 000** | **0,07** | **mois 44** |
   | Optimiste | 90 000 | 0,10 | mois 36 |

2. **Revenus : six flux** calculés mois par mois à partir des utilisateurs actifs. La commission baisse avec le volume : 2,5 % sous 100 commandes par mois, 2,0 % de 100 à 500, 1,5 % de 500 à 1 500, 1,0 % au-delà. Dès l'An 3, des livreurs externes sont autorisés (commission de 10 % sur 15 % des livraisons).
3. **Coûts : sept postes**, dont la flotte de motos (33 000 FCFA par moto et par mois, 30 motos en An 1, 100 au plafond), la formation des livreurs et un suivi qualité de 150 000 FCFA par mois.

Le budget de lancement du plan est de 49 500 000 FCFA. Les frais de paiement électronique de 1 % imposés par la BCEAO sont reversés à l'opérateur et ne comptent pas comme revenu. Le détail des hypothèses (panier moyen 3 000 FCFA, frais de livraison 1 200 FCFA, 2,5 commandes par utilisateur et par mois, etc.) figure dans `predict.py` et dans l'onglet « À propos du Modèle ».

## Le tableau de bord

| # | Onglet | Contenu |
|---|---|---|
| 1 | Vue d'ensemble | Audience selon 3 scénarios, chiffre d'affaires annuel, indicateurs clés |
| 2 | Revenus & Coûts | Revenus contre coûts, répartition des 6 flux, trésorerie cumulée |
| 3 | Données Terrain | Clients, livreurs, restaurants, concurrents actifs à Dakar |
| 4 | Scénarios | Comparaison des 3 scénarios, flux de l'An 1 |
| 5 | Monte Carlo | Distributions, P10 / P50 / P90, diagramme tornade |
| 6 | Charges & Trésorerie | Coûts empilés, marge nette, plan de trésorerie |
| 7 | Opérationnel | Commandes, livreurs, restaurants simulés, flotte de motos |
| 8 | Glossaire & Guide | Définitions (VAN, TRI, Monte Carlo, P10-P90…) |
| 9 | À propos du Modèle | Architecture, méthodologie, hypothèses, limites |

La barre latérale permet de modifier les paramètres du modèle (panier moyen, commandes, frais de livraison, marge, répartition des formules restaurants).

## Outils

Python · pandas · NumPy · SciPy (calibrage et VAN/TRI) · Plotly (graphiques) · Streamlit (tableau de bord)

## Lancer le projet

```bash
pip install pandas numpy scipy streamlit plotly
python predict.py              # génère outputs/results.json
streamlit run app.py           # lance le tableau de bord
```

## Structure

```
├── predict.py          # modèle : courbe S, revenus, coûts, VAN/TRI, Monte Carlo, export JSON
├── app.py              # tableau de bord Streamlit (9 onglets)
├── methodologie.py     # note méthodologique du business plan
├── figures_bp.py       # figures du business plan
├── clients.csv         # 100 répondants (réseau du fondateur, Dakar)
├── livreurs.csv        # 23 entretiens de livreurs
├── restaurants.csv     # 8 établissements
├── benchmarks.csv      # concurrents à Dakar
├── macro_senegal.csv   # données macroéconomiques du Sénégal
├── assets/             # logos
├── outputs/            # results.json (généré par predict.py)
├── docs/               # captures d'écran
└── requirements.txt
```

Le reste des fichiers (`primer.md`, `claude.md`, `hindsight.md`, `obsidian.md`, `token_optimization.md`, `memory.sh`) sont des notes de travail.

Contact : contact@ecantine.sn

Projet de Mario-Giovani ADUAYI-AKUE (Phlorisse) — [GitHub](https://github.com/magi22) · [LinkedIn](https://www.linkedin.com/in/phlorisse)

<details>
<summary>English</summary>

**E-Cantine: AI prediction model and business-plan dashboard** (ISM Dakar, 2026). A 5-year financial simulation for a food-delivery platform in Dakar: logistic S-curve growth of monthly active users under three scenarios, six revenue streams, seven cost lines, NPV / IRR, and 1,000 Monte Carlo runs, shown in a 9-tab Streamlit dashboard built with Python, pandas, NumPy, SciPy and Plotly. It uses field data from Dakar (100 customers, 23 couriers, 8 restaurants).

```bash
pip install pandas numpy scipy streamlit plotly
python predict.py
streamlit run app.py
```

</details>
