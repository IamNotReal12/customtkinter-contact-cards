import customtkinter as kc
from CTkColorPicker import *


class AgendaContactos(kc.CTk):
    def __init__(self):
        super().__init__()
        Colorframes = None

        def NombreColor():
            ColorNombre = AskColor()
            ColorNombreG = ColorNombre.get()

            if ColorNombreG:
                global ColorNombreD
                ColorNombreD = ColorNombreG

        def PaisColor():
            ColorPais = AskColor()
            ColorPaisG = ColorPais.get()

            if ColorPaisG:
                global ColorPaisD
                ColorPaisD = ColorPaisG

        def TelefonoColor():
            ColorTelefono = AskColor()
            ColorTelefonoG = ColorTelefono.get()

            if ColorTelefonoG:
                global ColorTelefonoD
                ColorTelefonoD = ColorTelefonoG

        def CorreoColor():
            ColorCorreo = AskColor()
            ColorCorreoG = ColorCorreo.get()

            if ColorCorreoG:
                global ColorCorreoD
                ColorCorreoD = ColorCorreoG

        def TrabajoColor():
            ColorTrabajo = AskColor()
            ColorTrabajoG = ColorTrabajo.get()

            if ColorTrabajoG:
                global ColorTrabajoD
                ColorTrabajoD = ColorTrabajoG

        self.fila_actual = 0
        self.fuente_titulo = ("Helvetica", 28, "bold")
        self.fuente_subtitulo = ("Helvetica", 16, "bold")
        self.fuente_interfaz = ("Helvetica", 14)

        self.after(0, lambda: self.state("zoomed"))
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 1), weight=1)

        self.CajaPrincipal = kc.CTkFrame(
            self,
            width=600,
            height=700,
            corner_radius=15,
            fg_color="#f4f6f9",
            border_width=5,
            border_color="#02385c",
        )
        self.CajaPrincipal.grid(row=0, column=0, sticky="W", padx=30, pady=30)
        self.CajaPrincipal.grid_propagate(False)
        self.CajaPrincipal.grid_columnconfigure(0, weight=1)

        self.Encabezado = kc.CTkLabel(
            self.CajaPrincipal,
            text="Creador de Contactos",
            font=self.fuente_titulo,
            text_color="#02385c",
        )
        self.Encabezado.grid(row=0, column=0, sticky="N", pady=(40, 20))

        self.FrameEntries = kc.CTkFrame(
            self.CajaPrincipal, width=500, height=500, fg_color="#ffffff"
        )
        self.FrameEntries.grid(row=1, column=0, padx=(20, 0))
        self.FrameEntries.grid_propagate(False)

        self.NombreEntry = kc.CTkEntry(
            self.FrameEntries,
            width=260,
            height=40,
            corner_radius=8,
            font=self.fuente_interfaz,
            placeholder_text="Nombre: ",
            fg_color="#f8fafc",
            border_width=2,
            border_color="#cbd5e1",
            text_color="#1e293b",
        )
        self.NombreEntry.grid(row=0, column=0, sticky="EW", padx=20, pady=(20, 10))

        self.TelefonoEntry = kc.CTkEntry(
            self.FrameEntries,
            width=260,
            height=40,
            corner_radius=8,
            font=self.fuente_interfaz,
            placeholder_text="Telefono: ",
            fg_color="#f8fafc",
            border_width=2,
            border_color="#cbd5e1",
            text_color="#1e293b",
        )
        self.TelefonoEntry.grid(row=1, column=0, sticky="EW", padx=20, pady=(20, 10))

        self.CorreoEntry = kc.CTkEntry(
            self.FrameEntries,
            width=260,
            height=40,
            corner_radius=8,
            font=self.fuente_interfaz,
            placeholder_text="Correo: ",
            fg_color="#f8fafc",
            border_width=2,
            border_color="#cbd5e1",
            text_color="#1e293b",
        )
        self.CorreoEntry.grid(row=2, column=0, sticky="EW", padx=20, pady=(20, 10))

        self.PaisEntry = kc.CTkEntry(
            self.FrameEntries,
            width=260,
            height=40,
            corner_radius=8,
            font=self.fuente_interfaz,
            placeholder_text="Pais: ",
            fg_color="#f8fafc",
            border_width=2,
            border_color="#cbd5e1",
            text_color="#1e293b",
        )
        self.PaisEntry.grid(row=3, column=0, sticky="EW", padx=20, pady=(20, 10))

        self.TrabajoEntry = kc.CTkEntry(
            self.FrameEntries,
            width=260,
            height=40,
            corner_radius=8,
            font=self.fuente_interfaz,
            placeholder_text="Trabajo: ",
            fg_color="#f8fafc",
            border_width=2,
            border_color="#cbd5e1",
            text_color="#1e293b",
        )
        self.TrabajoEntry.grid(row=4, column=0, sticky="EW", padx=20, pady=(20, 10))

        self.BotonGenerarTarjeta = kc.CTkButton(
            self.FrameEntries,
            text="Generar",
            width=260,
            height=45,
            corner_radius=8,
            font=("Helvetica", 14, "bold"),
            fg_color="#02385c",
            hover_color="#01253d",
            text_color="#ffffff",
            command=self.generar_tarjeta,
        )
        self.BotonGenerarTarjeta.grid(row=5, column=0, pady=(30, 0))

        self.FrameTarjetas = kc.CTkScrollableFrame(self, width=800, height=700)
        self.FrameTarjetas.grid(row=0, column=1, padx=(0, 100))
        self.FrameTarjetas.grid_columnconfigure(0, weight=1)

        self.BotonColorNombre = kc.CTkButton(
            self.FrameEntries,
            text="TextColor",
            width=100,
            height=40,
            corner_radius=8,
            font=("Helvetica", 12, "bold"),
            fg_color="#02385c",
            hover_color="#01253d",
            text_color="#ffffff",
            command=NombreColor,
        )
        self.BotonColorNombre.grid(row=0, column=1, padx=(0, 20), pady=(20, 10))

        self.BotonColorTelefono = kc.CTkButton(
            self.FrameEntries,
            text="TextColor",
            width=100,
            height=40,
            corner_radius=8,
            font=("Helvetica", 12, "bold"),
            fg_color="#02385c",
            hover_color="#01253d",
            text_color="#ffffff",
            command=TelefonoColor,
        )
        self.BotonColorTelefono.grid(row=1, column=1, padx=(0, 20), pady=(20, 10))

        self.BotonColorCorreo = kc.CTkButton(
            self.FrameEntries,
            text="TextColor",
            width=100,
            height=40,
            corner_radius=8,
            font=("Helvetica", 12, "bold"),
            fg_color="#02385c",
            hover_color="#01253d",
            text_color="#ffffff",
            command=CorreoColor,
        )
        self.BotonColorCorreo.grid(row=2, column=1, padx=(0, 20), pady=(20, 10))

        self.BotonColorPais = kc.CTkButton(
            self.FrameEntries,
            text="TextColor",
            width=100,
            height=40,
            corner_radius=8,
            font=("Helvetica", 12, "bold"),
            fg_color="#02385c",
            hover_color="#01253d",
            text_color="#ffffff",
            command=PaisColor,
        )
        self.BotonColorPais.grid(row=3, column=1, padx=(0, 20), pady=(20, 10))

        self.BotonColorTrabajo = kc.CTkButton(
            self.FrameEntries,
            text="TextColor",
            width=100,
            height=40,
            corner_radius=8,
            font=("Helvetica", 12, "bold"),
            fg_color="#02385c",
            hover_color="#01253d",
            text_color="#ffffff",
            command=TrabajoColor
        )
        self.BotonColorTrabajo.grid(row=4, column=1, padx=(0, 20), pady=(20, 10))

    def generar_tarjeta(self):
        global Colorframes, ColorNombreD, ColorPaisD, ColorTelefonoD,ColorCorreoD,ColorTrabajoD

        ColorFra = AskColor()
        Colorframes = ColorFra.get()

        if Colorframes == None:
            return

        nombre = self.NombreEntry.get()
        pais = self.PaisEntry.get()
        telefono = self.TelefonoEntry.get()
        trabajo = self.TrabajoEntry.get()
        correo = self.CorreoEntry.get()

        if not nombre:
            return

        tarjeta_nueva = kc.CTkFrame(
            self.FrameTarjetas,
            width=400,
            height=200,
            fg_color=Colorframes,
            border_width=2,
            border_color="#cbd5e1",
        )
        tarjeta_nueva.grid_propagate(False)

        tarjeta_nueva.grid(
            row=self.fila_actual, column=0, pady=10, padx=20, sticky="EW"
        )

        lbl_nombre = kc.CTkLabel(
            tarjeta_nueva,
            text=f"Nombre: {nombre}",
            font=self.fuente_subtitulo,
            text_color=ColorNombreD,
        )
        lbl_nombre.grid(row=0, column=0, padx=20, pady=5, sticky="W")

        lbl_pais = kc.CTkLabel(
            tarjeta_nueva,
            text=f"País: {pais}",
            font=self.fuente_subtitulo,
            text_color=ColorPaisD,
        )
        lbl_pais.grid(row=1, column=0, padx=20, pady=5, sticky="W")

        lbl_trabajo = kc.CTkLabel(
            tarjeta_nueva,
            text=f"Trabajo: {trabajo}",
            font=self.fuente_subtitulo,
            text_color=ColorTrabajoD,
        )
        lbl_trabajo.grid(row=2, column=0, padx=20, pady=5, sticky="W")

        lbl_correo = kc.CTkLabel(
            tarjeta_nueva,
            text=f"Correo: {correo}",
            font=self.fuente_subtitulo,
            text_color=ColorCorreoD,
        )
        lbl_correo.grid(row=3, column=0, padx=20, pady=5, sticky="W")

        lbl_telefono = kc.CTkLabel(
            tarjeta_nueva,
            text=f"Teléfono: {telefono}",
            font=self.fuente_subtitulo,
            text_color=ColorTelefonoD,
        )
        lbl_telefono.grid(row=4, column=0, padx=20, pady=5, sticky="W")

        self.fila_actual += 1

        self.NombreEntry.delete(0, "end")
        self.PaisEntry.delete(0, "end")
        self.TelefonoEntry.delete(0, "end")
        self.TrabajoEntry.delete(0, "end")
        self.CorreoEntry.delete(0, "end")


App = AgendaContactos()
App.mainloop()
