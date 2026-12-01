import pytest
from ms3.utils import features2tpcs


@pytest.mark.parametrize(
    "numeral, form, figbass, changes, key, minor, expected_chord_tones, expected_added_tones, expected_root",
    [
        # Ab major: Db=-5, Eb=-3, F=-1, G=1, Ab=-4, Bb=-2, C=0, E=4, C#=7
        ("IV", "", "", "0", "Ab", False, (0, -1, -4), (), -5),
        ("IV", "", "", "#20", "Ab", False, (0, 4, -4), (), -5),
        ("IV", "", "", "#0", "Ab", False, (7, -1, -4), (), -5),
        ("IV", "", "6", "0", "Ab", False, (-1, -4, 0), (), -5),
        # D major: G=1, A=3, B=5, D=2, F#=6
        ("IV", "", "6", "20", "D", False, (5, 2, 6, 3), (), 1),
        # C minor: C=0, Eb=-3, G=1, Bb=-2, B=5
        ("i", "", "", "0", "c", True, (-2, -3, 1), (), 0),
        ("i", "", "", "#0", "c", True, (5, -3, 1), (), 0),
        # Seventh chords: 0 refers to the diatonic lower neighbour of the root
        ("i", "M", "7", "#0", "c", True, (5, -3, 1, 5), (), 0),
        ("I", "", "7", "0", "C", False, (5, 4, 1, -2), (), 0),
        # Control cases: 7 on root-position triad and +0 remain additions
        ("IV", "", "", "7", "Ab", False, (-5, -1, -4), (0,), -5),
        ("IV", "", "", "+0", "Ab", False, (-5, -1, -4), (0,), -5),
    ],
)
def test_change_zero_replaces_root(
    numeral,
    form,
    figbass,
    changes,
    key,
    minor,
    expected_chord_tones,
    expected_added_tones,
    expected_root,
):
    result = features2tpcs(
        numeral,
        form=form,
        figbass=figbass,
        changes=changes,
        relativeroot=None,
        key=key,
        minor=minor,
        merge_tones=False,
        bass_only=False,
    )
    assert result == {
        "chord_tones": expected_chord_tones,
        "added_tones": expected_added_tones,
        "root": expected_root,
    }


def test_change_zero_matches_seven_on_inverted_triads():
    for figbass in ("6", "64"):
        with_zero = features2tpcs(
            "IV",
            form="",
            figbass=figbass,
            changes="0",
            key="Ab",
            minor=False,
            merge_tones=False,
        )
        with_seven = features2tpcs(
            "IV",
            form="",
            figbass=figbass,
            changes="7",
            key="Ab",
            minor=False,
            merge_tones=False,
        )
        assert with_zero == with_seven
