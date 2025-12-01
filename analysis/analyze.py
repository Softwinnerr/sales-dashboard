# =============================================================================
# ANALYSE DE VENTES - Script principal
# =============================================================================
# Ce script reçoit un CSV de ventes et génère:
# - Des statistiques clés (total, moyenne, croissance)
# - Des graphiques (tendance, répartition par produit)
# - Un JSON avec tous les résultats

import pandas as pd
import matplotlib.pyplot as plt
import json
import sys
import os
from datetime import datetime

# Configuration des graphiques
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 12


def charger_donnees(chemin_csv):
    """
    Charge le CSV et prépare les données.
    Colonnes attendues: date, produit, montant
    """
    df = pd.read_csv(chemin_csv)
    
    # Convertir la date en format datetime
    df['date'] = pd.to_datetime(df['date'])
    
    # Extraire mois et année pour les agrégations
    df['mois'] = df['date'].dt.to_period('M')
    df['mois_nom'] = df['date'].dt.strftime('%Y-%m')
    
    return df


def calculer_stats(df):
    """
    Calcule les statistiques clés des ventes.
    """
    stats = {}
    
    # Stats de base
    stats['total_ventes'] = float(df['montant'].sum())
    stats['nombre_transactions'] = int(len(df))
    stats['moyenne_transaction'] = float(df['montant'].mean())
    
    # Stats par mois
    ventes_par_mois = df.groupby('mois_nom')['montant'].sum()
    stats['moyenne_mensuelle'] = float(ventes_par_mois.mean())
    
    # Meilleur et pire mois
    stats['meilleur_mois'] = ventes_par_mois.idxmax()
    stats['meilleur_mois_montant'] = float(ventes_par_mois.max())
    stats['pire_mois'] = ventes_par_mois.idxmin()
    stats['pire_mois_montant'] = float(ventes_par_mois.min())
    
    # Meilleur produit
    ventes_par_produit = df.groupby('produit')['montant'].sum()
    stats['meilleur_produit'] = ventes_par_produit.idxmax()
    stats['meilleur_produit_montant'] = float(ventes_par_produit.max())
    
    # Croissance (premier mois vs dernier mois)
    mois_uniques = sorted(df['mois_nom'].unique())
    if len(mois_uniques) >= 2:
        premier_mois = ventes_par_mois[mois_uniques[0]]
        dernier_mois = ventes_par_mois[mois_uniques[-1]]
        croissance = ((dernier_mois - premier_mois) / premier_mois) * 100
        stats['croissance_pourcent'] = round(float(croissance), 1)
    else:
        stats['croissance_pourcent'] = 0
    
    return stats


def generer_graphique_tendance(df, output_dir):
    """
    Génère un graphique de la tendance des ventes par mois.
    """
    ventes_par_mois = df.groupby('mois_nom')['montant'].sum().reset_index()
    
    fig, ax = plt.subplots()
    ax.plot(ventes_par_mois['mois_nom'], ventes_par_mois['montant'], 
            marker='o', linewidth=2, markersize=8, color='#2563eb')
    ax.fill_between(ventes_par_mois['mois_nom'], ventes_par_mois['montant'], 
                    alpha=0.3, color='#2563eb')
    
    ax.set_xlabel('Mois')
    ax.set_ylabel('Ventes ($)')
    ax.set_title('Évolution des ventes mensuelles')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    chemin = os.path.join(output_dir, 'tendance.png')
    plt.savefig(chemin, dpi=150)
    plt.close()
    
    return 'tendance.png'


def generer_graphique_produits(df, output_dir):
    """
    Génère un graphique des ventes par produit.
    """
    ventes_par_produit = df.groupby('produit')['montant'].sum().sort_values(ascending=True)
    
    fig, ax = plt.subplots()
    colors = plt.cm.Blues(range(100, 250, 150 // len(ventes_par_produit)))
    bars = ax.barh(ventes_par_produit.index, ventes_par_produit.values, color=colors)
    
    # Ajouter les valeurs sur les barres
    for bar, value in zip(bars, ventes_par_produit.values):
        ax.text(value + 500, bar.get_y() + bar.get_height()/2, 
                f'${value:,.0f}', va='center', fontsize=10)
    
    ax.set_xlabel('Ventes totales ($)')
    ax.set_title('Ventes par produit')
    plt.tight_layout()
    
    chemin = os.path.join(output_dir, 'produits.png')
    plt.savefig(chemin, dpi=150)
    plt.close()
    
    return 'produits.png'


def generer_graphique_distribution(df, output_dir):
    """
    Génère un histogramme de la distribution des montants.
    """
    fig, ax = plt.subplots()
    ax.hist(df['montant'], bins=15, color='#10b981', edgecolor='white', alpha=0.8)
    
    # Ligne pour la moyenne
    moyenne = df['montant'].mean()
    ax.axvline(moyenne, color='#ef4444', linestyle='--', linewidth=2, 
               label=f'Moyenne: ${moyenne:,.0f}')
    
    ax.set_xlabel('Montant ($)')
    ax.set_ylabel('Nombre de transactions')
    ax.set_title('Distribution des montants de vente')
    ax.legend()
    plt.tight_layout()
    
    chemin = os.path.join(output_dir, 'distribution.png')
    plt.savefig(chemin, dpi=150)
    plt.close()
    
    return 'distribution.png'


def analyser(chemin_csv, output_dir='output'):
    """
    Fonction principale qui orchestre toute l'analyse.
    """
    # Créer le dossier output si nécessaire
    os.makedirs(output_dir, exist_ok=True)
    
    # Charger les données
    print("📂 Chargement des données...")
    df = charger_donnees(chemin_csv)
    print(f"   ✓ {len(df)} transactions chargées")
    
    # Calculer les stats
    print("📊 Calcul des statistiques...")
    stats = calculer_stats(df)
    print(f"   ✓ Total des ventes: ${stats['total_ventes']:,.0f}")
    
    # Générer les graphiques
    print("📈 Génération des graphiques...")
    graphiques = []
    graphiques.append(generer_graphique_tendance(df, output_dir))
    graphiques.append(generer_graphique_produits(df, output_dir))
    graphiques.append(generer_graphique_distribution(df, output_dir))
    print(f"   ✓ {len(graphiques)} graphiques générés")
    
    # Préparer le résultat final
    resultat = {
        'stats': stats,
        'graphiques': graphiques,
        'meta': {
            'fichier_analyse': chemin_csv,
            'date_analyse': datetime.now().isoformat(),
            'nombre_lignes': len(df)
        }
    }
    
    # Sauvegarder le JSON
    json_path = os.path.join(output_dir, 'resultats.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(resultat, f, indent=2, ensure_ascii=False)
    print(f"   ✓ Résultats sauvegardés dans {json_path}")
    
    return resultat


# =============================================================================
# POINT D'ENTRÉE
# =============================================================================

if __name__ == '__main__':
    # Si appelé avec un argument, utiliser ce fichier
    if len(sys.argv) > 1:
        chemin = sys.argv[1]
    else:
        # Sinon utiliser le fichier exemple
        chemin = 'sample_data/exemple_ventes.csv'
    
    # Lancer l'analyse
    print("\n" + "="*50)
    print("ANALYSE DE VENTES")
    print("="*50 + "\n")
    
    resultats = analyser(chemin)
    
    print("\n" + "="*50)
    print("RÉSUMÉ")
    print("="*50)
    print(f"""
    Total des ventes:     ${resultats['stats']['total_ventes']:,.0f}
    Croissance:           {resultats['stats']['croissance_pourcent']:+.1f}%
    Meilleur produit:     {resultats['stats']['meilleur_produit']}
    Meilleur mois:        {resultats['stats']['meilleur_mois']}
    Moyenne par mois:     ${resultats['stats']['moyenne_mensuelle']:,.0f}
    """)
