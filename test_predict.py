"""
Contrôle minimal : le paramètre salaires_base doit influencer le coût
salarial réel (sinon sa perturbation dans run_monte_carlo ne sert à rien),
sans changer le résultat par défaut.
Lancer : python test_predict.py
"""
from predict import DEFAULT_PARAMS, compute_mau_series, compute_revenues, compute_costs


def test_salaires_base_inchange_par_defaut():
    mau = compute_mau_series()
    rev = compute_revenues(mau)
    cost = compute_costs(mau, rev)
    assert cost[0]["cout_salaires"] == int(5_970_000 * 1.25)


def test_salaires_base_influence_le_cout():
    mau = compute_mau_series()
    rev = compute_revenues(mau)
    base = compute_costs(mau, rev)[0]["cout_salaires"]
    bas = compute_costs(mau, rev, {"salaires_base": DEFAULT_PARAMS["salaires_base"] * 0.5})[0]["cout_salaires"]
    haut = compute_costs(mau, rev, {"salaires_base": DEFAULT_PARAMS["salaires_base"] * 2.0})[0]["cout_salaires"]
    assert bas < base < haut


if __name__ == "__main__":
    test_salaires_base_inchange_par_defaut()
    test_salaires_base_influence_le_cout()
    print("OK")
