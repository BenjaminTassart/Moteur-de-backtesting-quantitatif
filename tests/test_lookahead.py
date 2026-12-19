import src.features as ft
import pandas as pd

cours_reference = pd.DataFrame(
    {
        "Close": [
            100, 102, 101, 103, 105, 104, 102, 106, 108, 107,
            109, 110, 108, 105, 103, 101, 104, 106, 105, 108,
            110, 113, 115, 112, 109, 111, 114, 116, 113, 115,
            117, 119, 116, 114, 112, 113, 114, 115, 117, 119,
            120, 123, 121, 125, 124, 122, 126, 128, 127, 130,
            132, 129, 125, 123, 126, 128, 131, 133, 130, 135
        ]
    },
    index=pd.bdate_range("2026-01-05", periods=60)
)

cours_futurs_modifies = pd.DataFrame(
    {
        "Close": [
            100, 102, 101, 103, 105, 104, 102, 106, 108, 107,
            109, 110, 108, 105, 103, 101, 104, 106, 105, 108,
            110, 113, 115, 112, 109, 111, 114, 116, 113, 115,
            117, 119, 116, 114, 112, 113, 114, 115, 117, 119,
            85, 78, 92, 65, 110, 150, 145, 180, 125, 95,
            70, 55, 80, 130, 200, 175, 160, 100, 75, 50
        ]
    },
    index=pd.bdate_range("2026-01-05", periods=60)
)

def test_lookahead():

    rendements_1j = ft.calculer_rendements(cours_reference,1)
    rendements_5j = ft.calculer_rendements(cours_reference,5)
    rendements_30j = ft.calculer_rendements(cours_reference,30)
    ecart_type = ft.calculer_ecart_type_glissant(cours_reference)
    z_score = ft.calculer_z_score_glissant(cours_reference)

    rendements_1j_modifies = ft.calculer_rendements(cours_futurs_modifies,1)
    rendements_5j_modifies = ft.calculer_rendements(cours_futurs_modifies,5)
    rendements_30j_modifies = ft.calculer_rendements(cours_futurs_modifies,30)
    ecart_type_modifie = ft.calculer_ecart_type_glissant(cours_futurs_modifies)
    z_score_modifie = ft.calculer_z_score_glissant(cours_futurs_modifies)

    pd.testing.assert_frame_equal(rendements_1j.iloc[:40],rendements_1j_modifies.iloc[:40])
    pd.testing.assert_frame_equal(rendements_5j.iloc[:40],rendements_5j_modifies.iloc[:40])
    pd.testing.assert_frame_equal(rendements_30j.iloc[:40],rendements_30j_modifies.iloc[:40])
    pd.testing.assert_series_equal(ecart_type.iloc[:40],ecart_type_modifie.iloc[:40])
    pd.testing.assert_series_equal(z_score.iloc[:40],z_score_modifie.iloc[:40])