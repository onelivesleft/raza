"""Editable outlines for Raza Register. Run with Python 3 and fontTools to rebuild the TTF."""
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path

# A 700-unit capital height. Rounded figures overshoot by 6 units; the sides
# of the zero stay vertical through the middle of a rotating face.
outlines = {
    "zero": """
        M260 706 Q457 706 457 500 L457 199 Q457 -6 260 -6 Q63 -6 63 199
        L63 500 Q63 706 260 706 Z
        M260 620 Q156 620 156 497 L156 202 Q156 80 260 80 Q364 80 364 202
        L364 497 Q364 620 260 620 Z""",
    "one": """
        M288 700 Q301 700 301 683 L301 83 H399 Q405 83 405 76 V8 Q405 0 397 0
        H112 Q104 0 104 8 V75 Q104 83 112 83 H205 V578 L99 512 Q91 507 88 517
        L70 572 Q68 580 77 586 L244 696 Q251 700 260 700 Z""",
    "two": """
        M59 530 Q66 706 259 706 Q446 706 446 529 Q446 432 347 324
        L153 113 Q142 99 138 85 H446 Q453 85 453 78 V8 Q453 0 445 0 H62
        Q53 0 53 11 V45 Q53 117 119 190 L280 367 Q351 444 351 520
        Q351 620 255 620 Q162 620 151 527 Q150 519 142 519 H66 Q58 519 59 530 Z""",
    "three": """
        M58 547 Q68 706 257 706 Q445 706 445 529 Q445 423 353 370
        Q456 329 456 199 Q456 -6 251 -6 Q66 -6 51 152 Q50 161 60 161 H136
        Q144 161 146 152 Q160 79 253 79 Q361 79 361 199 Q361 313 250 313
        H187 Q179 313 179 321 V389 Q179 397 187 397 H243 Q351 397 351 519
        Q351 622 253 622 Q166 622 154 548 Q153 539 144 539 H66 Q58 539 58 547 Z""",
    "four": """
        M277 700 H365 L157 260 H313 V420 Q313 428 321 428 H398 Q407 428 407 420
        V260 H466 Q474 260 474 252 V185 Q474 176 466 176 H407 V8 Q407 0 399 0
        H321 Q313 0 313 8 V176 H57 Q49 176 49 185 V246 Q49 257 55 269 Z""",
    "five": """
        M94 700 H431 Q439 700 439 692 V623 Q439 615 431 615 H177 L170 418
        Q210 439 265 439 Q454 439 454 232 V201 Q454 -6 250 -6
        Q68 -6 55 157 Q54 166 63 166 H140 Q147 166 149 157 Q161 79 252 79
        Q359 79 359 202 V231 Q359 353 253 353 Q195 353 155 317 L79 332
        L87 691 Q87 700 94 700 Z""",
    "six": """
        M405 684 L389 610 Q388 602 377 606 Q330 623 282 623 Q159 623 156 423
        Q209 461 278 461 Q456 461 456 247 V208 Q456 -6 259 -6
        Q62 -6 62 214 V389 Q62 706 282 706 Q348 706 405 684 Z
        M259 375 Q154 375 154 244 V207 Q154 79 259 79 Q362 79 362 208
        V242 Q362 375 259 375 Z""",
    "seven": """
        M54 700 H455 Q463 700 463 692 V638 L232 7 Q230 0 222 0 H134
        Q126 0 130 10 L360 614 H141 V571 Q141 564 133 564 H63 Q55 564 55 572 Z""",
    "eight": """
        M260 706 Q442 706 442 533 Q442 422 357 371 Q458 322 458 202
        Q458 -6 260 -6 Q62 -6 62 202 Q62 321 163 371 Q78 422 78 533 Q78 706 260 706 Z
        M260 622 Q169 622 169 526 Q169 409 260 409 Q351 409 351 526 Q351 622 260 622 Z
        M260 324 Q155 324 155 204 Q155 78 260 78 Q365 78 365 204 Q365 324 260 324 Z""",
    "plus": "M182 507 H258 V388 H382 V312 H258 V193 H182 V312 H58 V388 H182 Z",
    "minus": "M58 388 H382 V312 H58 Z",
}

digits = "zero one two three four five six seven eight nine".split()
order = [".notdef", "space", *digits, "plus", "minus"]


def build():
    font = FontBuilder(1080, isTTF=True)
    font.setupGlyphOrder(order)
    glyphs = {}
    metrics = {}
    for name in order:
        pen = TTGlyphPen(None)
        if name == "nine":
            # The same shoulder and bowl as six, turned through half a turn.
            parse_path(outlines["six"], TransformPen(pen, (-1, 0, 0, -1, 520, 700)))
        elif name in outlines:
            parse_path(outlines[name], pen)
        glyph = pen.glyph()
        glyphs[name] = glyph
        bearing = min((x for x, y in glyph.coordinates), default=0) if glyph.numberOfContours else 0
        metrics[name] = (520 if name in digits else 440, bearing)

    font.setupGlyf(glyphs)
    font.setupHorizontalMetrics(metrics)
    font.setupHorizontalHeader(ascent=830, descent=-250)
    cmap = {ord(str(n)): name for n, name in enumerate(digits)}
    cmap.update({32: "space", 43: "plus", 45: "minus", 0x2212: "minus"})
    font.setupCharacterMap(cmap)
    font.setupNameTable({
        "familyName": "Raza Register", "styleName": "Regular",
        "uniqueFontIdentifier": "Raza Register 1.000", "fullName": "Raza Register",
        "psName": "RazaRegister-Regular", "version": "Version 1.000",
    })
    font.setupOS2(sTypoAscender=830, sTypoDescender=-250, sTypoLineGap=0,
                  usWinAscent=830, usWinDescent=250, sCapHeight=700, sxHeight=500,
                  usWeightClass=500, fsSelection=0x40)
    font.setupPost()
    font.setupMaxp()
    font.font["head"].created = font.font["head"].modified = 3847478400
    font.font.recalcTimestamp = False
    font.save(Path(__file__).with_name("RazaRegister-Regular.ttf"))


if __name__ == "__main__":
    build()
