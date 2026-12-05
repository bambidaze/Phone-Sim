init -999 python:
    if not "zenpy_fonts" in renpy.session:
        renpy.session["zenpy_fonts"] = {}
    if not "old_get_font" in renpy.session:
        try:
            renpy.session["old_get_font"]  = renpy.text.font.get_font;
            def zenpy_get_font_hook(*args):
                if args[0].find("anubis_fonts") == -1 and renpy.session["zenpy_fonts"] != None and _preferences.language in renpy.session["zenpy_fonts"] and 'Default' in renpy.session["zenpy_fonts"][_preferences.language]:
                    replace_font = renpy.session["zenpy_fonts"][_preferences.language]["Default"]
                    args = (replace_font,) + args[1:]
                return  renpy.session["old_get_font"](*args)
            renpy.text.font.get_font = zenpy_get_font_hook
        except:
            pass

translate es_anubisbr python:
    font_values = {
        "interface_text_font": "tl/es_anubisbr/anubis_fonts/GoogleSansFlex_24pt-Regular.ttf",
        "button_text_font": "tl/es_anubisbr/anubis_fonts/GoogleSansFlex_24pt-Regular.ttf",
        "choice_button_text_font": "tl/es_anubisbr/anubis_fonts/GoogleSansFlex_24pt-Regular.ttf",
        "text_font": "tl/es_anubisbr/anubis_fonts/GoogleSansFlex_24pt-Regular.ttf",
        "name_text_font": "tl/es_anubisbr/anubis_fonts/GoogleSansFlex_24pt-Regular.ttf",
        "Default": "tl/es_anubisbr/anubis_fonts/GoogleSansFlex_24pt-Regular.ttf"
    }
    if not "zenpy_fonts" in renpy.session:
        renpy.session["zenpy_fonts"] = {}
   
    if not "es_anubisbr" in renpy.session["zenpy_fonts"]:
        renpy.session["zenpy_fonts"]["es_anubisbr"]  = {}
        for font_key in font_values:
            if font_values[font_key].strip() != "" and font_key != "Default":
                renpy.session["zenpy_fonts"]["es_anubisbr"][font_key] = {"object": FontGroup().add(font_values[font_key], 0x5187, 0x5187).add(font_values[font_key], 0x5463, 0x5463).add(font_values[font_key], 0x5c44, 0x5c44).add(font_values[font_key], 0x5c4c, 0x5c4c).add(font_values[font_key], 0x808f, 0x808f).add(font_values[font_key], 0x6294, 0x6294).add(font_values[font_key], 0x2014, 0x201F).add(font_values[font_key], 0x2E80, 0xffff).add(font_values[font_key], 0x0000, 0xffff)}
            elif font_key == "Default":
                renpy.session["zenpy_fonts"]["es_anubisbr"]["Default"] = font_values[font_key]
    for key_zenpy_fonts in renpy.session["zenpy_fonts"]["es_anubisbr"]:
        if hasattr(gui,key_zenpy_fonts) and key_zenpy_fonts != "Default":
            setattr(gui,key_zenpy_fonts,renpy.session["zenpy_fonts"]["es_anubisbr"][key_zenpy_fonts]["object"])






# Credits to anonymousException for help 
# https://github.com/anonymousException/renpy-translator/tree/main