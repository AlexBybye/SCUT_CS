# Shared scene for the one-file bootloader and the source launcher.
namespace eval ::harnessSplash {
    variable stage 1
    variable timer ""
    variable ending -1
    variable sampleCount 144
    variable messages {
        "U N P A C K I N G   L O C A L   R U N T I M E"
        "L O A D I N G   L O C A L   S E T T I N G S"
        "P R E P A R I N G   L A U N C H E R"
        "L A U N C H E R   R E A D Y"
    }
}

proc ::harnessSplash::ease {value} {
    set value [expr {max(0.0, min(1.0, $value))}]
    return [expr {$value * $value * (3.0 - 2.0 * $value)}]
}

proc ::harnessSplash::level {r g b amount} {
    return [format "#%02x%02x%02x" \
        [expr {int(5 + ($r - 5) * $amount)}] \
        [expr {int(13 + ($g - 13) * $amount)}] \
        [expr {int(24 + ($b - 24) * $amount)}]]
}

proc ::harnessSplash::ring {index x y rx ry degrees sections} {
    variable c
    variable orbit
    variable sampleCount
    set tilt [expr {$degrees * acos(-1) / 180.0}]
    set ct [expr {cos($tilt)}]
    set st [expr {sin($tilt)}]
    set points {}
    for {set i 0} {$i <= $sampleCount} {incr i} {
        set angle [expr {$i * 2 * acos(-1) / $sampleCount}]
        set px [expr {$rx * cos($angle)}]
        set py [expr {$ry * sin($angle)}]
        lappend points [expr {$x+$px*$ct-$py*$st}] [expr {$y+$px*$st+$py*$ct}]
    }
    foreach {from to strength} $sections {
        lappend orbit($index,arcs) [list [$c create line \
            {*}[lrange $points [expr {2*$from}] [expr {2*$to+1}]] \
            -smooth 1 -width 1 -state hidden] $strength]
    }
    set orbit($index,points) $points
    # Several contiguous pieces shape each moving highlight. The taper and the
    # wider, darker passes are the scattering around the fine specular edge.
    for {set i 0} {$i < 9} {incr i} {
        lappend orbit($index,light) [$c create line 0 0 0 0 -smooth 1 -width 1 -state hidden]
        lappend orbit($index,halo) [$c create line 0 0 0 0 -smooth 1 -width 4 -state hidden]
    }
    foreach item $orbit($index,light) {
        $c raise $item
    }
}

proc ::harnessSplash::illuminate {index tail direction amount} {
    variable c
    variable orbit
    variable sampleCount
    set points $orbit($index,points)
    set i 0
    foreach light $orbit($index,light) halo $orbit($index,halo) \
            strength {.08 .14 .23 .36 .54 .75 .93 .67 .25} {
        set from [expr {int($tail + $direction * $i * 2)}]
        set to [expr {$from + $direction * 3}]
        set first [expr {max(0, min($from, $to))}]
        set last [expr {min($sampleCount, max($from, $to))}]
        if {$last <= $first || $amount < .02} {
            $c itemconfigure $light -state hidden
            $c itemconfigure $halo -state hidden
        } else {
            set coords [lrange $points [expr {2*$first}] [expr {2*$last+1}]]
            $c coords $halo {*}$coords
            $c coords $light {*}$coords
            set power [expr {$strength * $amount}]
            $c itemconfigure $halo -state normal -fill [level 27 57 93 $power]
            $c itemconfigure $light -state normal -fill [level 176 218 255 $power]
        }
        incr i
    }
}

proc ::harnessSplash::random {} {
    variable seed
    set seed [expr {(1664525*$seed + 1013904223) & 0xffffffff}]
    return [expr {$seed/4294967296.0}]
}

proc ::harnessSplash::particles {age} {
    variable c
    variable dust
    set gather [ease [expr {($age - .18)/.79}]]
    set release [ease [expr {($age - .98)/.92}]]
    set visible [ease [expr {($age - .08)/.55}]]
    foreach mote $dust {
        lassign $mote item angle distance speed brightness size
        set spin [expr {$angle + $speed * $age + .83*$gather}]
        set radius [expr {$distance * (1 - .76*$gather + .81*$release)}]
        set x [expr {300 + $radius*cos($spin)}]
        set y [expr {237 - 79*$gather + 116*$release + .94*$radius*sin($spin)}]
        set shimmer [expr {$brightness*$visible*(.77+.23*cos(4*$angle+1.4*$age))}]
        set length [expr {$size + (1-$release)*$gather*$distance*.025}]
        $c coords $item $x $y [expr {$x + $length*sin($spin)}] [expr {$y - $length*cos($spin)}]
        $c itemconfigure $item -fill [level 115 183 245 $shimmer]
    }
}

proc ::harnessSplash::wipe {name image first last fraction} {
    variable art
    variable reveal
    set width [expr {int([image width $art($image)] * $fraction)}]
    set left $reveal($name)
    if {$width > $left} {
        $art(${image}Visible) copy $art($image) -from $left $first $width $last -to $left $first
        set reveal($name) $width
    }
    return $width
}

proc ::harnessSplash::startupStage {next} {
    variable stage
    variable messages
    variable c
    if {$next >= $stage && $next <= 3} {
        set stage $next
        $c itemconfigure status -text [lindex $messages $stage]
    }
}

proc ::harnessSplash::readStage {} {
    variable phaseFile
    if {$phaseFile ne "" && [file exists $phaseFile]} {
        if {![catch {
            set handle [::open $phaseFile r]
            try { set phase [read $handle 1] } finally { close $handle }
        }] && $phase in {1 2 3 4}} {
            if {$phase == 4} {
                finish 0
            } elseif {$phase == 3} {
                startupStage 3
                finish 1
            } else {
                startupStage $phase
            }
        }
    }
}

proc ::harnessSplash::finish {fade} {
    variable ending
    if {!$fade} {
        dispose
    } elseif {$ending < 0} {
        set ending [clock clicks -milliseconds]
    }
}

proc ::harnessSplash::dispose {} {
    variable timer
    variable art
    variable window
    variable closeCommand
    if {$timer ne ""} {
        after cancel $timer
        set timer ""
    }
    destroy $window
    image delete {*}[array values art]
    if {$closeCommand ne ""} {
        {*}$closeCommand
    }
}

proc ::harnessSplash::tick {} {
    variable timer
    variable start
    variable ending
    variable window
    variable c
    variable orbit
    variable stage
    variable phaseFile
    variable reveal
    set timer ""
    readStage
    if {![winfo exists $window]} { return }

    set now [clock clicks -milliseconds]
    set age [expr {max(0.0, ($now - $start)/1000.0)}]
    if {$ending >= 0} {
        set fade [ease [expr {($now - $ending)/165.0}]]
        if {$fade >= 1} { dispose; return }
        wm attributes $window -alpha [expr {1-$fade}]
    }

    set forming [ease [expr {($age-.25)/.69}]]
    set settling [ease [expr {($age-1.6)/1.2}]]
    if {$age < 3.0} {
        for {set ring 0} {$ring < 3} {incr ring} {
            foreach arc $orbit($ring,arcs) {
                lassign $arc item weight
                $c itemconfigure $item -state normal -fill [level 55 98 151 [expr {$weight*$forming}]]
            }
        }
    }
    set pulse [expr {$forming*(.82 - .29*$settling)}]
    illuminate 0 [expr {111 - 55*$forming + 7*sin($age*.58)}] -1 [expr {$pulse*.72}]
    illuminate 1 [expr {3 + 20*$forming + 8*sin($age*.78 + .7)}] 1 $pulse
    illuminate 2 [expr {13 + 12*sin($age*.48 + 1.1)}] -1 [expr {$pulse*.55}]
    particles $age

    if {$age < 1.04} {
        set focus [ease [expr {($age-.17)/.72}]]
        set beam [expr {1.0-[ease [expr {($age-.83)/.21}]]}]
        $c coords core 300 [expr {244 - 86*$focus}]
        $c itemconfigure core -state [expr {$age > .14 && $beam > .2 ? "normal" : "hidden"}]
    } else {
        $c itemconfigure core -state hidden
    }

    if {$age >= .87 && $reveal(yb) < 140} {
        set part [ease [expr {($age-.87)/.43}]]
        set edge [wipe yb yb 0 124 $part]
        $c coords mark 230 [expr {104+8*(1-$part)}]
        $c coords ignition [expr {232+$edge}] [expr {158-26*$part}]
        $c itemconfigure ignition -state [expr {$part > .08 && $part < .97 ? "normal" : "hidden"}]
    }

    if {$age >= 1.29 && $reveal(bottom) < 440} {
        set upper [ease [expr {($age-1.29)/.42}]]
        set lower [ease [expr {($age-1.36)/.44}]]
        wipe top title 0 48 $upper
        set edge [wipe bottom title 48 104 $lower]
        $c coords sweep [expr {81+$edge}] [expr {263+19*$lower}]
        $c itemconfigure sweep -state [expr {$lower > .035 && $lower < .985 ? "normal" : "hidden"}]
    }

    if {$age >= 1.78 && $age < 2.9} {
        foreach {item r g b from duration} {
            credit 213 223 237 1.78 .29
            divider 86 114 145 2.08 .28
            dividerGem 154 194 222 2.19 .19
            byok 210 224 242 2.17 .26
            subtitle 158 181 209 2.28 .24
            rail 52 80 112 2.36 .21
            status 155 177 205 2.38 .24
        } {
            set amount [ease [expr {($age-$from)/$duration}]]
            $c itemconfigure $item -fill [level $r $g $b $amount] \
                -state [expr {$amount > 0 ? "normal" : "hidden"}]
        }
    }

    if {$age >= 2.34} {
        set travel [expr {fmod(($age-2.34)*.65, 1.0)}]
        set head [expr {$stage == 3 ? 244.0 : 324*$travel}]
        set left [expr {$stage == 3 ? 0 : max(0,$head-80)}]
        set right [expr {min(244,$head)}]
        set visible [expr {$right > $left ? "normal" : "hidden"}]
        foreach {item y} {fillGlow 525 fillLine 525} {
            $c coords $item [expr {178+$left}] $y [expr {178+$right}] $y
            $c itemconfigure $item -state $visible
        }
        $c coords tracer [expr {178+$right}] 525
        $c itemconfigure tracer -state [expr {$head < 244 && $head > 6 ? "normal" : "hidden"}]
    }

    set interval [expr {$ending >= 0 ? 15 : ($age < 2.75 ? 25 : 60)}]
    set timer [after $interval [namespace code tick]]
}

proc ::harnessSplash::open {target assets phaseFilePath onClose geometry} {
    variable c
    variable window $target
    variable phaseFile $phaseFilePath
    variable closeCommand $onClose
    variable art
    variable dust {}
    variable reveal
    variable seed 38492
    variable stage
    variable messages
    variable start
    variable orbit
    set reveal(yb) 0
    set reveal(top) 0
    set reveal(bottom) 0
    foreach {name data} $assets {
        set art($name) [image create photo -data $data]
    }
    foreach name {yb title} {
        set art(${name}Visible) [image create photo \
            -width [image width $art($name)] -height [image height $art($name)]]
    }
    set c [string trimright $window .].scene
    canvas $c -width 600 -height 600 -background #020710 -highlightthickness 0
    $c create image 0 0 -anchor nw -image $art(atmosphere)
    $c create rectangle 0 0 599 599 -outline #182639 -width 1
    ring 0 299 272 282 206 -37 {2 39 .54 49 80 .20 86 121 .44 125 142 .24}
    ring 1 301 315 335 132 -29 {2 56 .49 65 92 .17 104 141 .24}
    ring 2 336 418 362 128 -26 {0 50 .38 53 69 .19}

    for {set i 0} {$i < 82} {incr i} {
        set angle [expr {[random]*2*acos(-1)}]
        set radius [expr {76 + 328*sqrt([random])}]
        set speed [expr {.032+.11*[random]}]
        set opacity [expr {.09+.64*pow([random], 2.6)}]
        set size [expr {.72+2.4*pow([random], 4)}]
        set item [$c create line 0 0 0 0 -width 1 -capstyle round]
        lappend dust [list $item $angle $radius $speed $opacity $size]
    }

    $c create image 230 104 -anchor nw -image $art(ybVisible) -tags mark
    $c create image 80 238 -anchor nw -image $art(titleVisible)
    $c create image 300 244 -image $art(flare) -state hidden -tags core
    $c create image 300 158 -image $art(spark) -state hidden -tags ignition
    $c create image 80 267 -image $art(flare) -state hidden -tags sweep
    $c create text 300 360 -text "Created By Klosure" -font {{Segoe UI Light} -17} -state hidden -tags credit
    $c create line 196 392 404 392 -width 1 -state hidden -tags divider
    $c create line 299 392 301 392 -width 2 -state hidden -tags dividerGem
    $c create text 300 423 -text "B Y O K" -font {{Segoe UI} -26} -state hidden -tags byok
    $c create text 300 452 -text "B R I N G   Y O U R   O W N   K E Y" -font {{Segoe UI} -11} -state hidden -tags subtitle
    $c create line 178 525 422 525 -width 2 -capstyle round -state hidden -tags rail
    $c create line 178 525 178 525 -width 5 -capstyle round -fill #213f61 -state hidden -tags fillGlow
    $c create line 178 525 178 525 -width 2 -capstyle round -fill #addefc -state hidden -tags fillLine
    $c create image 178 525 -image $art(spark) -state hidden -tags tracer
    $c create text 300 553 -text [lindex $messages $stage] -font {{Segoe UI} -11} -state hidden -tags status
    pack $c
    wm title $window "SCUT SENIOR HARNESS"
    wm overrideredirect $window 1
    wm geometry $window $geometry
    wm attributes $window -topmost 1
    wm deiconify $window
    set start [clock clicks -milliseconds]
    tick
}

proc ::harnessSplash::center {x y width height} {
    set left [expr {$x + ($width-600)/2}]
    set top [expr {$y + ($height-600)/2}]
    return [format "600x600+%d+%d" $left $top]
}
