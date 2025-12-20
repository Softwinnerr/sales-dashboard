# Sales Dashboard

Un dashboard d'analyse de ventes full stack. Uploadez un fichier CSV et obtenez instantanément des statistiques, graphiques et insights sur vos données.

![Dashboard Preview](output/tendance.png)

## Fonctionnalités

- **Upload CSV** — Glissez-déposez ou sélectionnez votre fichier
- **Analyse automatique** — Stats calculées instantanément
- **Visualisations** — Graphiques de tendance, répartition par produit, distribution
- **Indicateurs clés** — Total des ventes, croissance, meilleur produit

## Stack technique

| Couche | Technologies |
|--------|--------------|
| **Frontend** | HTML5, Tailwind CSS, JavaScript |
| **Backend** | Node.js, Express.js |
| **Analyse** | Python, Pandas, Matplotlib |

## Structure du projet

```
sales-dashboard/
├── analysis/              # Scripts Python
│   ├── analyze.py         # Analyse principale
│   └── requirements.txt
├── backend/               # Serveur Express
│   ├── server.js          # Point d'entrée
│   ├── routes/
│   │   └── upload.js      # Route d'upload
│   └── uploads/           # Fichiers temporaires
├── frontend/              # Interface web
│   ├── index.html
│   └── src/
│       └── main.js
├── output/                # Graphiques générés
└── sample_data/           # Données exemple
```

## Installation

### Prérequis

- Node.js (v18+)
- Python 3.x
- pip

### 1. Cloner le projet

```bash
git clone https://github.com/Softwinnerr/sales-dashboard.git
cd sales-dashboard
```

### 2. Installer les dépendances Python

```bash
pip install -r analysis/requirements.txt
```

### 3. Installer les dépendances Backend

```bash
cd backend
npm install
```

### 4. Installer les dépendances Frontend

```bash
cd ../frontend
npm install
```

## Lancement

Ouvrir deux terminaux:

**Terminal 1 — Backend**
```bash
cd backend
npm start
```
→ API sur http://localhost:3000

**Terminal 2 — Frontend**
```bash
cd frontend
npm start
```
→ Interface sur http://localhost:3001

## Format CSV attendu

Le fichier CSV doit contenir 3 colonnes:

| Colonne | Type | Description |
|---------|------|-------------|
| `date` | YYYY-MM-DD | Date de la transaction |
| `produit` | Texte | Nom du produit |
| `montant` | Nombre | Montant en $ |

**Exemple:**
```csv
date,produit,montant
2024-01-15,Laptop,1500
2024-01-16,Souris,45
2024-01-17,Clavier,85
```

## Statistiques générées

- **Total des ventes** — Somme de tous les montants
- **Nombre de transactions** — Nombre de lignes
- **Croissance** — Comparaison premier vs dernier mois
- **Meilleur produit** — Produit avec le plus de ventes
- **Meilleur/Pire mois** — Mois avec le plus/moins de revenus
- **Moyenne par transaction** — Montant moyen
- **Moyenne mensuelle** — Revenus moyens par mois

## Graphiques

1. **Tendance mensuelle** — Évolution des ventes dans le temps
2. **Ventes par produit** — Répartition du chiffre d'affaires
3. **Distribution** — Histogramme des montants de transaction

## API Endpoints

| Méthode | Route | Description |
|---------|-------|-------------|
| GET | `/` | Status de l'API |
| POST | `/api/upload` | Upload et analyse d'un CSV |
| GET | `/output/:filename` | Récupérer un graphique |

## Tester l'API

```bash
curl -X POST -F "file=@sample_data/exemple_ventes.csv" http://localhost:3000/api/upload
```

## Améliorations futures

- [ ] Prédiction des ventes (ML)
- [ ] Export PDF des rapports
- [ ] Comparaison multi-fichiers
- [ ] Authentification utilisateur
- [ ] Déploiement cloud

## Auteur

**Jeremie Konan**
- GitHub: (https://github.com/Softwinnerr)
- LinkedIn:(https://linkedin.com/in/jeremie-konan)
- Email: jeremiesofty24@gmail.com



