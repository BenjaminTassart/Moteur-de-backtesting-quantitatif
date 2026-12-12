import src.labels as lb
import pandas as pd
import pytest as pt

fausse_data1 = pd.DataFrame(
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

fausse_data2 = pd.DataFrame(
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
    
    cible_5j = lb.rendement_futur(fausse_data1,5)
    cible_5j_autre = lb.rendement_futur(fausse_data2,5)
    
    pd.testing.assert_series_equal(cible_5j.iloc[:35],cible_5j_autre.iloc[:35])

    assert pd.isna(cible_5j[len(cible_5j)-5:]).all()
    assert pd.isna(cible_5j_autre[len(cible_5j_autre)-5:]).all()

    assert pd.notna(cible_5j[:55]).all()
    assert pd.notna(cible_5j_autre[:55]).all()

    assert (len(cible_5j) == 60)
    assert (len(cible_5j_autre) == 60)

    assert(pt.approx(cible_5j.iloc[0]) == 0.04)

    for i in range(35,55):
        assert(cible_5j.iloc[i] != cible_5j_autre.iloc[i])
