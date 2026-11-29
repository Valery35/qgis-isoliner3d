# -*- coding: utf-8 -*-
#
# Isoliner3D - 3D-просмотр поверхностей (QGIS).
# © 2026 ООО «Информ++» (www.informpp.ru).
# SPDX-License-Identifier: GPL-2.0-or-later

import numpy as np
import pytest

from isoliner3d.cleanup import mesh_volume, shell_defects
from isoliner3d.tools.surface_to_body import close_surface
from isoliner3d.toolspec import ToolError


def test_sloped_surface_in_project_coordinates():
    v = [[435000, 6062000, 100], [435020, 6062000, 104],
         [435020, 6062010, 104], [435000, 6062010, 100]]
    verts, faces, area, volume = close_surface(v, [[0, 1, 2], [3, 2, 0]], 90)
    assert (len(verts), len(faces)) == (8, 12)
    assert shell_defects(verts, faces) == (0, 0)
    assert area == 200
    assert volume == 2400
    assert mesh_volume(verts, faces) == pytest.approx(volume)


def test_surface_with_hole():
    v = np.array([(x, y, 3) for y in range(4) for x in range(4)])
    f = []
    for y in range(3):
        for x in range(3):
            if (x, y) != (1, 1):
                a = y * 4 + x
                f.extend(((a, a + 1, a + 5), (a, a + 5, a + 4)))
    verts, faces, area, volume = close_surface(v, f, 1)
    assert shell_defects(verts, faces) == (0, 0)
    assert (area, volume) == (8, 16)
    assert mesh_volume(verts, faces) == pytest.approx(volume)


def test_surface_rejects_level_touching_surface_and_repeated_faces():
    v = [[0, 0, 5], [1, 0, 5], [0, 1, 5]]
    with pytest.raises(ToolError, match="Отметка дна"):
        close_surface(v, [[0, 1, 2]], 5)
    with pytest.raises(ToolError, match="Грани поверхности"):
        close_surface(v, [[0, 1, 2], [2, 1, 0]], 0)
