import src.metriques as mt
import pandas as pd
import pytest as pt

def test_calculer_sharpe_ratio():

    data = pd.DataFrame({'Close': [100, 105, 110, 115, 120]},index = pd.bdate_range("2026-01-05", periods=5))
    taux_sans_risque = 0.02
    frais_marche_pourcentage = 0.001
    frais_marche_somme = 1
    signaux = [1, 1, 1, 1, 1]
    somme_argent = 1000

    sharpe_ratio = mt.ratio_sharpe(data, taux_sans_risque, frais_marche_pourcentage, frais_marche_somme, signaux, somme_argent)

    assert sharpe_ratio == pt.approx(12.6, abs=1e-1)

def test_calculer_drawdown_max():
    data = pd.DataFrame({'Close': [100, 105, 110, 115, 120]},index = pd.bdate_range("2026-01-05", periods=5))
    frais_marche_pourcentage = 0.001
    frais_marche_somme = 1
    signaux = [1, 0, 1, 1, 1]
    somme_argent = 1000

    drawdown_max = mt.drawdown_max(data, frais_marche_pourcentage, frais_marche_somme, signaux, somme_argent)

    assert drawdown_max == pt.approx(0.00195, abs=1e-5)

def test_calculer_turnover():
    signaux = [1, 0, 1, 1, 0, 1]

    turnover = mt.turnover(signaux)


    assert turnover == 4

