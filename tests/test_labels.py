import src.labels as lb
import pandas as pd
import pytest as pt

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

def test_rendement_futur():
    
    rendements_futurs_reference = lb.calculer_rendements_futurs(cours_reference,5)
    rendements_futurs_modifies = lb.calculer_rendements_futurs(cours_futurs_modifies,5)
    
    pd.testing.assert_series_equal(rendements_futurs_reference.iloc[:35],rendements_futurs_modifies.iloc[:35])

    assert pd.isna(rendements_futurs_reference[len(rendements_futurs_reference)-5:]).all()
    assert pd.isna(rendements_futurs_modifies[len(rendements_futurs_modifies)-5:]).all()

    assert pd.notna(rendements_futurs_reference[:55]).all()
    assert pd.notna(rendements_futurs_modifies[:55]).all()

    assert (len(rendements_futurs_reference) == 60)
    assert (len(rendements_futurs_modifies) == 60)

    assert(pt.approx(rendements_futurs_reference.iloc[0]) == 0.04)

    for indice_seance in range(35,55):
        assert(rendements_futurs_reference.iloc[indice_seance] != rendements_futurs_modifies.iloc[indice_seance])
