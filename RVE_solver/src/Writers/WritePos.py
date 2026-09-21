#!/usr/bin/env python3
#
#  Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)
#
# Licensed under the GNU Lesser General Public License, version 3
# or (at your option) any later version.
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Lesser General Public License as
# published by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public
# License along with this program. If not, see
# <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: LGPL-3.0-or-later
#

def writeScriptPlot(fileName, jobName, iload, eps):
    """ Gnuplot file
    """

    plot_mappings = {
            '-11': (5, 11), '-ZZ': (5, 11),
            '-22': (3, 9),  '-XX': (3, 9),
            '-33': (4, 10), '-YY': (4, 10),
            '-23': (8, 14), '-XY': (8, 14),
            '-13': (6, 12), '-YZ': (6, 12),
            '-12': (7, 13), '-XZ': (7, 13),
            '-11c': (5, 11), '-ZZ': (5, 11),
            '-22c': (3, 9),  '-XX': (3, 9),
            '-33c': (4, 10), '-YYc': (4, 10)
    }
        
    stream = open(fileName, 'w')

    stream.write('set autoscale\n')
    stream.write('unset log\n')
    stream.write('unset label\n')
    stream.write('set xtic auto\n')
    stream.write('set ytic auto\n')
    if iload in plot_mappings:
        iload_tem = iload.replace("-", "")
        stream.write(f'set xlabel "Strain, E{iload_tem} (-)"\n')
        stream.write(f'set ylabel "Stress, S{iload_tem} (MPa)"\n')
    stream.write(f'set xr [0.0:{eps}]\n')
    stream.write('#set yr [0.0:100]\n')
    stream.write('set key right bottom\n')
    stream.write('set grid\n')
    stream.write('set size square\n')
    stream.write('\n')
    stream.write(f'system("alya-sets {jobName}-element.sld.set 1")\n')
    stream.write('system("mv alya-sets.out alya-ele-sets.out")\n')
    stream.write('\n')             
    stream.write('set style line 1 lt 1 lc rgb "black" lw 2.5 pt 2\n')
    stream.write('set style line 2 lt 1 lc rgb "red" lw 1.0 pt 2\n')
    stream.write('set style line 3 lt 1 lc rgb "blue" lw 1.5 pt 2\n')
    stream.write('\n')
    if iload in plot_mappings:
        x_col, y_col = plot_mappings[iload]
        stream.write(f'plot "alya-ele-sets.out" using (${x_col}):(${y_col}) title "Alya" with lines ls 1\n')
            
    stream.close()

    return

def writeScriptPlot2(fileName, jobName, iload, eps):
    """ Gnuplot file
    """

    plot_mappings = {
            '-11': (4, 10), '-ZZ': (4, 10),
            '-22': (2, 8),  '-XX': (2, 8),
            '-33': (3, 9),  '-YY': (3, 9),
            '-23': (7, 13), '-XY': (7, 13),
            '-13': (5, 11), '-YZ': (5, 11),
            '-12': (6, 12), '-XZ': (6, 12),
            '-11c': (4, 10), '-ZZc': (4, 10),
            '-22c': (2, 8),  '-XXc': (2, 8),
            '-33c': (3, 9),  '-YYc': (3, 9)
    }
        
    stream = open(fileName, 'w')

    stream.write('set autoscale\n')
    stream.write('unset log\n')
    stream.write('unset label\n')
    stream.write('set xtic auto\n')
    stream.write('set ytic auto\n')
    if iload in plot_mappings:
        iload_tem = iload.replace("-", "")
        stream.write(f'set xlabel "Strain, E{iload_tem} (-)"\n')
        stream.write(f'set ylabel "Stress, S{iload_tem} (MPa)"\n')
    stream.write(f'set xr [0.0:{eps}]\n')
    stream.write('#set yr [0.0:100]\n')
    stream.write('set key right bottom\n')
    stream.write('set grid\n')
    stream.write('set size square\n')
    stream.write('\n')            
    stream.write('set style line 1 lt 1 lc rgb "black" lw 2.5 pt 2\n')
    stream.write('set style line 2 lt 1 lc rgb "red" lw 1.0 pt 2\n')
    stream.write('set style line 3 lt 1 lc rgb "blue" lw 1.5 pt 2\n')
    stream.write('\n')
    if iload in plot_mappings:
        x_col, y_col = plot_mappings[iload]
        stream.write(f'plot "{jobName}-micro.sld.res" using (${x_col}):(${y_col}) title "Alya" with lines ls 1\n')
            
    stream.close()

    return
