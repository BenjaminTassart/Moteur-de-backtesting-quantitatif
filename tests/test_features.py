from src.features import calculer_rendements, calculer_z_score_glissant,calculer_ecart_type_glissant
import src.data_loader
import pandas as pd
import pytest as pt


def test_rendements_sur_plusieurs_periodes():

    cours_simules = pd.DataFrame({"Close":[120,110]},index=pd.to_datetime(["2026-01-01","2026-01-02"]))

    rendements_1j = calculer_rendements(cours_simules,1)
    assert rendements_1j["rendement"].iloc[1] == (110/120 - 1)

    cours_originaux = pd.DataFrame({"Close":[120,110]},index=pd.to_datetime(["2026-01-01","2026-01-02"]))
    pd.testing.assert_frame_equal(cours_originaux,cours_simules)

    cours_simules = pd.DataFrame({"Close": list(range(100, 106))},index=pd.bdate_range("2026-01-05", periods=6),)

    rendements_5j = calculer_rendements(cours_simules,5)
    assert rendements_5j["rendement"].iloc[5] == pt.approx(0.05)

    cours_originaux = pd.DataFrame({"Close": list(range(100, 106))},index=pd.bdate_range("2026-01-05", periods=6),)
    pd.testing.assert_frame_equal(cours_originaux,cours_simules)

    cours_simules = pd.DataFrame({"Close": list(range(100, 131))},index=pd.bdate_range("2026-01-05", periods=31))

    rendements_30j = calculer_rendements(cours_simules,30)
    assert rendements_30j["rendement"].iloc[30] == pt.approx(0.3)

    cours_originaux = pd.DataFrame({"Close": list(range(100, 131))},index=pd.bdate_range("2026-01-05", periods=31))
    pd.testing.assert_frame_equal(cours_originaux,cours_simules)

def test_ecart_type_glissant():
        
    cours_simules = pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)

    ecart_type = calculer_ecart_type_glissant(cours_simules)
    print(ecart_type)
    assert ecart_type.iloc[-1]==pt.approx(0.0559017)

    cours_originaux =  pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)
    pd.testing.assert_frame_equal(cours_originaux,cours_simules)

def test_z_score_glissant():
        
    cours_simules = pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)

    z_score = calculer_z_score_glissant(cours_simules)
    print(z_score)
    assert z_score.iloc[-1]==pt.approx(4.2485292)

    cours_originaux = pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)
    pd.testing.assert_frame_equal(cours_originaux,cours_simules)