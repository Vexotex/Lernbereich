from manim import *
import numpy as np

class KomplexerZeiger(Scene):
    def construct(self):
        # Ebene erstellen
        ebene = ComplexPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=6,
            y_length=6,
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_width": 1,
                "stroke_opacity": 0.3
            }
        ).add_coordinates()
        
        # Achsen beschriften
        x_label = ebene.get_x_axis_label("Re", direction=DOWN, buff=0.2)
        y_label = ebene.get_y_axis_label("Im", direction=LEFT, buff=0.2)
        
        self.play(Create(ebene), Write(x_label), Write(y_label))
        self.wait(1)
        
        # Startkomplexe Zahl (z.B. 2 + i)
        start_z = 2 + 1j
        end_z = -2 - 1j  # Nach 180° Drehung
        
        # Zeiger erstellen
        pfeil = Arrow(
            start=ebene.n2p(0),
            end=ebene.n2p(start_z),
            stroke_color=RED,
            stroke_width=6,
            buff=0,
            max_tip_length_to_length_ratio=0.15
        )
        
        # Punkt am Ende des Zeigers
        punkt = Dot(ebene.n2p(start_z), color=RED, radius=0.08)
        
        # Komplexe Zahl als Text
        zahl_text = MathTex(f"z = {start_z.real:.1f} + {start_z.imag:.1f}i", font_size=36)
        zahl_text.next_to(punkt, RIGHT, buff=0.3)
        
        # Winkelbogen
        winkel_bogen = Arc(
            radius=0.8,
            angle=PI,
            start_angle=np.angle(start_z),
            color=GREEN,
            stroke_width=4
        )
        
        # Winkeltext
        winkel_text = MathTex("\\phi = 180^\\circ", font_size=30)
        winkel_text.move_to(ebene.n2p(1.5 * np.exp(1j * (np.angle(start_z) + PI/2))))
        
        # Alles anzeigen
        self.play(
            GrowArrow(pfeil),
            Create(punkt),
            Write(zahl_text)
        )
        self.wait(1)
        
        # Winkelbogen und Text hinzufügen
        self.play(Create(winkel_bogen), Write(winkel_text))
        self.wait(1)
        
        # Drehungsanimation
        self.play(
            Rotate(pfeil, angle=PI, about_point=ebene.n2p(0)),
            Rotate(punkt, angle=PI, about_point=ebene.n2p(0)),
            Rotate(winkel_bogen, angle=PI, about_point=ebene.n2p(0)),
            Rotate(winkel_text, angle=PI, about_point=ebene.n2p(0)),
            run_time=3,
            rate_func=smooth
        )
        
        # Text aktualisieren
        neue_zahl_text = MathTex(f"z = {end_z.real:.1f} + {end_z.imag:.1f}i", font_size=36)
        neue_zahl_text.next_to(ebene.n2p(end_z), LEFT, buff=0.3)
        
        self.play(
            Transform(zahl_text, neue_zahl_text)
        )
        
        # Mathematische Erklärung
        erklärung = VGroup(
            MathTex("z \\rightarrow -z", font_size=36),
            MathTex("e^{i\\pi} = -1", font_size=36),
            MathTex("z \\cdot e^{i\\pi} = -z", font_size=36)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        
        erklärung.to_corner(DL)
        erklärung_box = SurroundingRectangle(erklärung, color=BLUE, buff=0.3, stroke_width=2)
        
        self.play(
            Create(erklärung_box),
            LaggedStart(*[Write(eq) for eq in erklärung], lag_ratio=0.5)
        )
        
        self.wait(2)
        
        # Zusammenfassung
        zusammenfassung = Text(
            "180° Drehung = Multiplikation mit -1",
            font_size=32,
            color=YELLOW
        )
        zusammenfassung.to_edge(DOWN)
        
        self.play(Write(zusammenfassung))
        self.wait(3)

class ExponentialZeiger(Scene):
    def construct(self):
        # Ebene erstellen
        ebene = ComplexPlane(
            x_range=[-2.5, 2.5, 1],
            y_range=[-2.5, 2.5, 1],
            x_length=7,
            y_length=7,
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_width": 1,
                "stroke_opacity": 0.3
            }
        ).add_coordinates()
        
        ebene.get_x_axis_label("Re")
        ebene.get_y_axis_label("Im")
        
        self.play(Create(ebene))
        self.wait(1)
        
        # Parameter x für den Winkel (in Einheiten von pi)
        x_start = 0.25  # Start bei 45° (π/4)
        x_end = 1.25    # Ende bei 225° (5π/4) - 180° Drehung
        
        # Zeiger erstellen
        pfeil = always_redraw(lambda:
            Arrow(
                start=ebene.n2p(0),
                end=ebene.n2p(np.exp(1j * PI * x_start)),
                stroke_color=RED,
                stroke_width=6,
                buff=0,
                max_tip_length_to_length_ratio=0.1
            )
        )
        
        # Punkt am Ende
        punkt = always_redraw(lambda:
            Dot(ebene.n2p(np.exp(1j * PI * x_start)), color=RED, radius=0.08)
        )
        
        # Einheitskreis - erst hell, dann verblassen
        einheitskreis = Circle(radius=ebene.n2p(1)[0], color=WHITE, stroke_width=2)
        self.play(Create(einheitskreis))
        
        # Einheitskreis verblassen lassen
        self.play(einheitskreis.animate.set_stroke(opacity=0.3)) 
        
        # Exponentialform anzeigen
        exp_formel = always_redraw(lambda:
            MathTex(
                f"z = e^{{i\\pi \\cdot {x_start:.2f}}}", 
                f"= e^{{i \\cdot {x_start:.2f}\\pi}}",
                font_size=36
            ).to_edge(UR)
        )
        
        # Winkelinformation
        winkel_text = always_redraw(lambda:
            MathTex(
                f"\\phi = {x_start:.2f}\\pi = {x_start*180:.1f}^\\circ",
                font_size=32,
                color=GREEN
            ).next_to(exp_formel, DOWN, aligned_edge=LEFT)
        )
        
        # Komponenten-Darstellung
        komponenten = always_redraw(lambda:
            MathTex(
                f"= \\cos({x_start:.2f}\\pi) + i\\cdot\\sin({x_start:.2f}\\pi)",
                f"= {np.cos(PI*x_start):.2f} + i\\cdot{np.sin(PI*x_start):.2f}",
                font_size=28
            ).next_to(winkel_text, DOWN, aligned_edge=LEFT)
        )
        
        self.play(
            GrowArrow(pfeil),
            Create(punkt),
            Write(exp_formel),
            Write(winkel_text),
            Write(komponenten)
        )
        self.wait(2)
        
        # Winkelbogen
        winkel_bogen = always_redraw(lambda:
            Arc(
                radius=0.5,
                angle=PI * x_start,
                start_angle=0,
                color=GREEN,
                stroke_width=5
            )
        )
        
        self.play(Create(winkel_bogen))
        self.wait(1)
        
        # Animation der 180° Drehung
        x_value = ValueTracker(x_start)
        
        pfeil.add_updater(lambda p: p.become(
            Arrow(
                start=ebene.n2p(0),
                end=ebene.n2p(np.exp(1j * PI * x_value.get_value())),
                stroke_color=RED,
                stroke_width=6,
                buff=0,
                max_tip_length_to_length_ratio=0.1
            )
        ))
        
        exp_formel.add_updater(lambda e: e.become(
            MathTex(
                f"z = e^{{i\\pi \\cdot {x_value.get_value():.2f}}}", 
                f"= e^{{i \\cdot {x_value.get_value():.2f}\\pi}}",
                font_size=36
            ).to_edge(UR)
        ))
        
        winkel_text.add_updater(lambda w: w.become(
            MathTex(
                f"\\phi = {x_value.get_value():.2f}\\pi = {x_value.get_value()*180:.1f}^\\circ",
                font_size=32,
                color=GREEN
            ).next_to(exp_formel, DOWN, aligned_edge=LEFT)
        ))
        
        komponenten.add_updater(lambda k: k.become(
            MathTex(
                f"= \\cos({x_value.get_value():.2f}\\pi) + i\\cdot\\sin({x_value.get_value():.2f}\\pi)",
                f"= {np.cos(PI*x_value.get_value()):.2f} + i\\cdot{np.sin(PI*x_value.get_value()):.2f}",
                font_size=28
            ).next_to(winkel_text, DOWN, aligned_edge=LEFT)
        ))
        
        winkel_bogen.add_updater(lambda w: w.become(
            Arc(
                radius=0.5,
                angle=PI * x_value.get_value(),
                start_angle=0,
                color=GREEN,
                stroke_width=5
            )
        ))
        
        # Drehungsanimation
        self.play(
            x_value.animate.set_value(x_end),
            run_time=4,
            rate_func=smooth
        )
        self.wait(2)
        
        # Mathematische Erklärung der Drehung
        erklärung = VGroup(
            MathTex("180^\\circ\\text{ Drehung:}", font_size=32),
            MathTex("x \\rightarrow x + 1", font_size=36, color=YELLOW),
            MathTex("e^{i\\pi x} \\rightarrow e^{i\\pi (x + 1)}", font_size=36),
            MathTex("= e^{i\\pi x} \\cdot e^{i\\pi}", font_size=36),
            MathTex("= e^{i\\pi x} \\cdot (-1)", font_size=36),
            MathTex("= -e^{i\\pi x}", font_size=36)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        
        erklärung.to_corner(DL)
        erklärung_box = SurroundingRectangle(erklärung, color=BLUE, buff=0.3)
        
        self.play(Create(erklärung_box), Write(erklärung))
        self.wait(3)
        
        # Zusammenfassung
        zusammenfassung = Text(
            "180° Drehung = x → x + 1 in e^(iπx)",
            font_size=32,
            color=ORANGE
        )
        zusammenfassung.to_edge(DOWN)
        
        self.play(Write(zusammenfassung))
        self.wait(3)

class KontinuierlicheDrehung(Scene):
    def construct(self):
        """Zeigt eine kontinuierliche Drehung über mehrere 180°-Intervalle"""
        
        # Ebene
        ebene = ComplexPlane(
            x_range=[-1.5, 1.5, 1],
            y_range=[-1.5, 1.5, 1],
            background_line_style={"stroke_opacity": 0.3}
        )
        
        einheitskreis = Circle(radius=ebene.n2p(1)[0], color=WHITE)
        
        self.play(Create(ebene), Create(einheitskreis))
        
        # Wertetracker für x
        x_tracker = ValueTracker(0)
        
        # Zeiger
        zeiger = always_redraw(lambda:
            Arrow(
                start=ebene.n2p(0),
                end=ebene.n2p(np.exp(1j * PI * x_tracker.get_value())),
                stroke_color=YELLOW,
                stroke_width=6,
                buff=0
            )
        )
        
        # Exponentialformel
        formel = always_redraw(lambda:
            MathTex(
                f"e^{{i\\pi \\cdot {x_tracker.get_value():.2f}}}",
                font_size=36
            ).to_edge(UP)
        )
        
        # Winkelanzeige
        winkel_anzeige = always_redraw(lambda:
            MathTex(
                f"\\phi = {x_tracker.get_value()*180:.0f}^\\circ",
                font_size=32,
                color=GREEN
            ).next_to(formel, DOWN)
        )
        
        self.play(
            GrowArrow(zeiger),
            Write(formel),
            Write(winkel_anzeige)
        )
        
        # Mehrere 180° Drehungen
        drehungen = [
            (0, 1),    # 0° → 180°
            (1, 2),    # 180° → 360°  
            (2, 3),    # 360° → 540°
            (3, 0)     # 540° → 0° (zurück zum Start)
        ]
        
        for start, ende in drehungen:
            self.play(
                x_tracker.animate.set_value(ende),
                run_time=3,
                rate_func=smooth
            )
            self.wait(1)
        
        self.wait(2)

class EinfacherExponentialZeiger(Scene):
    def construct(self):
        # Titel
        title = Text("Komplexer Zeiger: Exponentialform", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Ebene erstellen
        ebene = ComplexPlane(
            x_range=[-2, 2, 1],
            y_range=[-2, 2, 1],
            background_line_style={"stroke_opacity": 0.3}
        )
        self.play(Create(ebene))
        
        # Einheitskreis - erst hell, dann verblassen
        einheitskreis = Circle(radius=ebene.n2p(1)[0], color=WHITE, stroke_width=2)
        self.play(Create(einheitskreis))
        
        # Einheitskreis verblassen lassen
        self.play(einheitskreis.animate.set_stroke(opacity=0.3))
        
        # Startposition (45°)
        start_winkel = PI/4
        zeiger = Arrow(
            start=ebene.n2p(0),
            end=ebene.n2p(np.exp(1j * start_winkel)),
            stroke_color=YELLOW,
            stroke_width=6,
            buff=0,
            max_tip_length_to_length_ratio=0.15
        )
        
        # Exponentialformel
        formel = MathTex("z = e^{i\\phi}", font_size=32)
        formel.to_edge(UR)
        
        # Winkelanzeige
        winkel_text = MathTex("\\phi = 45^\\circ", font_size=28, color=GREEN)
        winkel_text.next_to(formel, DOWN, aligned_edge=LEFT)
        
        self.play(
            GrowArrow(zeiger),
            Write(formel),
            Write(winkel_text)
        )
        self.wait(1)
        
        # Einfache Drehungsanimation um 180°
        self.play(
            Rotate(zeiger, angle=PI, about_point=ebene.n2p(0)),
            Transform(winkel_text, MathTex("\\phi = 225^\\circ", font_size=28, color=GREEN)
                     .next_to(formel, DOWN, aligned_edge=LEFT)),
            run_time=3
        )
        
        self.wait(2)

class ExponentialZeigerMitFormel(Scene):
    def construct(self):
        # Titel
        title = Text("Komplexer Zeiger in Exponentialform", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Ebene erstellen
        ebene = ComplexPlane(
            x_range=[-2, 2, 1],
            y_range=[-2, 2, 1],
            background_line_style={"stroke_opacity": 0.3}
        )
        self.play(Create(ebene))
        
        # Einheitskreis mit niedriger Opazität
        einheitskreis = Circle(radius=ebene.n2p(1)[0], color=WHITE, stroke_opacity=0.2)
        self.add(einheitskreis)
        
        # ValueTracker für den Winkel
        winkel = ValueTracker(PI/4)  # Start bei 45°
        
        # Zeiger mit Updater
        zeiger = always_redraw(lambda: 
            Arrow(
                start=ebene.n2p(0),
                end=ebene.n2p(np.exp(1j * winkel.get_value())),
                stroke_color=YELLOW,
                stroke_width=8,
                buff=0,
                max_tip_length_to_length_ratio=0.1
            )
        )
        
        # Exponential-Formel die mit der Zeigerspitze mitwandert
        exp_formel = always_redraw(lambda:
            MathTex(
                f"e^{{i \\cdot {winkel.get_value()/PI:.2f}\\pi}}",
                font_size=28,
                color=BLUE
            ).next_to(
                ebene.n2p(np.exp(1j * winkel.get_value())), 
                RIGHT if np.cos(winkel.get_value()) >= 0 else LEFT,
                buff=0.2
            )
        )
        
        # Winkelanzeige in Grad
        winkel_text = always_redraw(lambda:
            MathTex(
                f"\\phi = {winkel.get_value() * 180/PI:.0f}^\\circ",
                font_size=32,
                color=GREEN
            ).to_edge(UR)
        )
        
        # Alles auf einmal anzeigen
        self.add(zeiger, exp_formel, winkel_text)
        self.wait(1)
        
        # Glatte Drehung um 180°
        self.play(
            winkel.animate.set_value(PI/4 + PI),
            run_time=4,
            rate_func=smooth
        )
        
        self.wait(2)
        
class ExponentialZeigerOptimierteFormel(Scene):
    def construct(self):
        # Noch bessere Version mit verschiedenen Skalierungsoptionen
        
        # Ebene
        ebene = ComplexPlane(
            x_range=[-2.5, 2.5, 1],
            y_range=[-2.5, 2.5, 1],
            background_line_style={"stroke_opacity": 0.2}
        )
        
        # Einheitskreis
        einheitskreis = Circle(radius=ebene.n2p(1)[0], color=WHITE, stroke_opacity=0.15)
        
        # Winkel-Tracker
        phi = ValueTracker(PI/4)
        
        # Zeiger
        zeiger = always_redraw(lambda:
            Arrow(
                ebene.n2p(0),
                ebene.n2p(np.exp(1j * phi.get_value())),
                color=YELLOW,
                stroke_width=8,
                buff=0
            )
        )
        
        # Skalierungsfaktor für den Ankerpunkt
        skala = 1.4  # Formel wird außerhalb des Einheitskreises positioniert
        
        # Unsichtbarer Ankerpunkt für glatte Formelbewegung
        anker = always_redraw(lambda:
            Dot(
                point=ebene.n2p(skala * np.exp(1j * phi.get_value())),
                radius=0.001,
                fill_opacity=0.0
            )
        )
        
        # Exponential-Formel am Ankerpunkt
        exp_formel = always_redraw(lambda:
            MathTex(
                f"e^{{i \\cdot {phi.get_value()/PI:.2f}\\pi}}",
                font_size=26,
                color=BLUE
            ).next_to(anker, RIGHT, buff=0.15)
        )
        
        # Winkel-Anzeige
        grad_text = always_redraw(lambda:
            MathTex(
                f"{phi.get_value() * 180/PI:.0f}^\\circ",
                font_size=24,
                color=GREEN
            ).to_edge(UR)
        )
        
        # Alles hinzufügen
        self.add(ebene, einheitskreis, zeiger, anker, exp_formel, grad_text)
        self.wait(0.5)
        
        # 180° Drehung - jetzt mit komplett glatter Formelbewegung
        self.play(
            phi.animate.set_value(PI/4 + PI),
            run_time=5,
            rate_func=smooth
        )
        
        self.wait(1)

class ExponentialZeigerMittig(Scene):
    def construct(self):
        # Ebene
        ebene = ComplexPlane(
            x_range=[-2.5, 2.5, 1],
            y_range=[-2.5, 2.5, 1],
            background_line_style={"stroke_opacity": 0.2}
        )
        
        einheitskreis = Circle(radius=ebene.n2p(1)[0], color=WHITE, stroke_opacity=0.15)
        
        # Winkel-Tracker
        phi = ValueTracker(PI/4)
        
        # Zeiger
        zeiger = always_redraw(lambda:
            Arrow(
                ebene.n2p(0),
                ebene.n2p(np.exp(1j * phi.get_value())),
                color=YELLOW,
                stroke_width=8,
                buff=0
            )
        )
        
        # Formel direkt auf dem skalierten Punkt
        exp_formel = always_redraw(lambda:
            MathTex(
                f"e^{{i \\cdot {phi.get_value()/PI:.2f}\\pi}}",
                font_size=24,
                color=BLUE
            ).move_to(ebene.n2p(1.4 * np.exp(1j * phi.get_value())))
        )
        
        self.add(ebene, einheitskreis, zeiger, exp_formel)
        
        # Drehung
        self.play(
            phi.animate.set_value(PI/4 + PI),
            run_time=4,
            rate_func=smooth
        )
        
        self.wait(2)
        
class EigenerMix(Scene):
    def construct(self):
        # Ebene erstellen
        ebene = ComplexPlane(
            x_range=[-2.5, 2.5, 1],
            y_range=[-2.5, 2.5, 1],
            x_length=7,
            y_length=7,
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_width": 1,
                "stroke_opacity": 0.3
            }
        ).add_coordinates()
        
        ebene.get_x_axis_label("Re")
        ebene.get_y_axis_label("Im")
        
        self.play(Create(ebene))
        self.wait(1)
        
        # Winkel-Tracker
        phi = ValueTracker(PI/4)
        
        # Zeiger
        zeiger = always_redraw(lambda:
            Arrow(
                ebene.n2p(0),
                ebene.n2p(np.exp(1j * phi.get_value())),
                color=YELLOW,
                stroke_width=4,
                buff=0
            )
        )
        
        # Allgemeine Formel
        allgemeine_formel = MathTex(
            "f(t) = e^{i \\pi t}",
            font_size=24,
            color=WHITE
        ).to_edge(UR).shift(DOWN * 0.3)
        
        # Formel mit Variable t (weiß, nur t in Grün)
        exp_formel = always_redraw(lambda:
            MathTex(
                "e^{i \\cdot \\pi \\cdot ", "t", "}",
                font_size=24
            ).set_color_by_tex("t", GREEN).move_to(ebene.n2p(1.4 * np.exp(1j * phi.get_value())))
        )
        
        # t-Wert Anzeige
        t_text = always_redraw(lambda:
            MathTex(
                f"t = {phi.get_value()/PI:.2f}",
                font_size=24,
                color=GREEN
            ).next_to(allgemeine_formel, DOWN, aligned_edge=LEFT)
        )
        
        # Einheitskreis - erst hell, dann verblassen
        einheitskreis = Circle(radius=ebene.n2p(1)[0], color=WHITE, stroke_width=2)
         
        self.play(Write(allgemeine_formel))
        self.play(GrowArrow(zeiger))
        self.play(Create(einheitskreis))
        self.play(einheitskreis.animate.set_stroke(opacity=0.3))    # Einheitskreis verblassen 
        self.play(
            Write(exp_formel)
            )
        self.play(Write(t_text))

        # Drehung
        self.play(
            phi.animate.set_value(PI/4 + 4 * PI),
            run_time=6,
            rate_func=smooth
        )
        
        self.wait(2)
        

# Zum Ausführen:
# uv run manim -pql script_name.py KomplexerZeiger