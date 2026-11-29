# -*- coding: utf-8 -*-
#
# Isoliner3D - 3D-просмотр поверхностей (QGIS).
# © 2026 ООО «Информ++» (www.informpp.ru).
# SPDX-License-Identifier: GPL-2.0-or-later
#
"""2.27 Тело из поверхности. Идея из QGIS 3D Studio."""

from collections import Counter

import numpy as np

from ..iso3d import weld
from ..toolspec import N_, Param, Result, Tool, ToolError


def close_surface(verts, faces, base):
    """Замкнуть согласованный TIN отвесными стенками и плоским дном."""
    f = np.asarray(faces, dtype=np.int64)
    if not f.size:
        raise ToolError(N_("В поверхности нет треугольников."))
    v, f = weld(verts, f)
    if not np.isfinite(base) or base >= v[f, 2].min():
        raise ToolError(N_("Отметка дна должна быть ниже всех вершин поверхности."))

    # Одной точке в плане соответствует одна высота.
    if len(np.unique(v[:, :2], axis=0)) != len(v):
        raise ToolError(N_("В одной точке плана несколько отметок поверхности."))
    a = v[f[:, 1], :2] - v[f[:, 0], :2]
    b = v[f[:, 2], :2] - v[f[:, 0], :2]
    cross = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]
    if np.any(cross == 0):
        raise ToolError(N_("Есть треугольники без площади в плане."))
    flip = cross < 0
    f[flip] = f[flip, ::-1]

    edges = Counter((int(i), int(j)) for a, b, c in f
                    for i, j in ((a, b), (b, c), (c, a)))
    if any(n != 1 for n in edges.values()):
        raise ToolError(N_("Грани поверхности повторяются или перекрываются по ребру."))
    border = [(i, j) for i, j in edges if (j, i) not in edges]
    if not border or any(n != 2 for n in Counter(
            k for edge in border for k in edge).values()):
        raise ToolError(N_("Рёбра поверхности не образуют замкнутые контуры."))

    n = len(v)
    bottom = v.copy()
    bottom[:, 2] = base
    walls = [(j, i, i + n) for i, j in border]
    walls += [(j, i + n, j + n) for i, j in border]
    shell = np.vstack((f, f[:, ::-1] + n, walls))
    area = np.abs(cross) / 2
    volume = np.dot(area, (v[f, 2] - base).mean(axis=1))
    return np.vstack((v, bottom)), shell, float(area.sum()), float(volume)


def run(values, report):
    mesh = values["INPUT"]
    base = float(values["BASE"])
    if report.canceled():
        return {}
    v, f, area, volume = close_surface(mesh["verts"], mesh["faces"], base)
    out = Result([("volume", "double"), ("plan_area", "double"),
                  ("zmin", "double"), ("zmax", "double")],
                 name=N_("Тело из поверхности"))
    out.add({"verts": v, "faces": f},
            [volume, area, base, float(v[:, 2].max())])
    report.info(N_("Объём тела %.3f м3, площадь в плане %.3f м2."),
                volume, area)
    return {"OUTPUT": out}


SPEC = Tool(
    code="2.27", name="surface_to_body", title=N_("Тело из поверхности"),
    group="2",
    help=N_("Замыкает триангулированную поверхность вертикальными стенками "
            "и горизонтальным дном. Грани должны стыковаться целыми рёбрами "
            "и не перекрываться в плане. Участки и отверстия поверхности "
            "сохраняются. X, Y и Z должны быть в метрах."),
    params=[
        Param("INPUT", "mesh", N_("Поверхность (TIN или треугольники с Z)"),
              N_("Слой треугольных граней. На каждой точке плана одна высота.")),
        Param("BASE", "number", N_("Отметка дна, м"),
              N_("Постоянная отметка ниже всей поверхности."), default=0.0),
        Param("OUTPUT", "sink", N_("Тело из поверхности"),
              N_("Замкнутая оболочка с объёмом, площадью в плане и отметками.")),
    ],
    run=run)
