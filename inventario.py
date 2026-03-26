import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import csv
import os

class SistemaInventario:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Inventario")
        self.root.geometry("1000x650")
        
        # Aplicar tema oscuro
        self.aplicar_tema_oscuro()
        
        # Inicializar base de datos
        self.init_db()
        
        # Crear interfaz
        self.crear_interfaz()
        
        # Agregar firma del programador
        self.agregar_firma()
        
        # Cargar datos iniciales
        self.cargar_productos_combo()
        self.actualizar_lista_productos()
        self.actualizar_lista_ingresos()
        self.actualizar_lista_ventas()
        
        # Mostrar ubicación de la base de datos
        self.mostrar_ubicacion_db()
        
    def aplicar_tema_oscuro(self):
        """Aplicar tema oscuro a la interfaz"""
        # Colores del tema oscuro (estilo Claude)
        bg_dark = "#1e1e1e"  # Fondo principal oscuro
        bg_medium = "#2d2d2d"  # Fondo medio
        bg_light = "#3d3d3d"  # Fondo claro para widgets
        fg_text = "#e0e0e0"  # Texto claro
        accent = "#cc8866"  # Color de acento (café/naranja suave)
        
        # Configurar colores de fondo
        self.root.configure(bg=bg_dark)
        
        # Estilo para ttk widgets
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar Notebook (pestañas)
        style.configure('TNotebook', background=bg_dark, borderwidth=0)
        style.configure('TNotebook.Tab', background=bg_medium, foreground=fg_text, 
                       padding=[20, 10], borderwidth=0)
        style.map('TNotebook.Tab', background=[('selected', bg_light)], 
                 foreground=[('selected', accent)])
        
        # Configurar Frames
        style.configure('TFrame', background=bg_dark)
        style.configure('TLabelframe', background=bg_dark, foreground=fg_text, borderwidth=1)
        style.configure('TLabelframe.Label', background=bg_dark, foreground=accent, 
                       font=('Arial', 10, 'bold'))
        
        # Configurar Labels
        style.configure('TLabel', background=bg_dark, foreground=fg_text)
        
        # Configurar Buttons
        style.configure('TButton', background=bg_light, foreground=fg_text, 
                       borderwidth=1, focuscolor='none', padding=[10, 5])
        style.map('TButton', background=[('active', accent)], 
                 foreground=[('active', '#ffffff')])
        
        # Configurar Entry
        style.configure('TEntry', fieldbackground=bg_light, foreground=fg_text, 
                       borderwidth=1, insertcolor=fg_text)
        
        # Configurar Combobox
        style.configure('TCombobox', fieldbackground=bg_light, foreground=fg_text, 
                       background=bg_light, borderwidth=1, arrowcolor=fg_text)
        style.map('TCombobox', fieldbackground=[('readonly', bg_light)],
                 selectbackground=[('readonly', bg_light)])
        
        # Configurar Treeview
        style.configure('Treeview', background=bg_light, foreground=fg_text, 
                       fieldbackground=bg_light, borderwidth=0)
        style.configure('Treeview.Heading', background=bg_medium, foreground=accent, 
                       borderwidth=1, font=('Arial', 9, 'bold'))
        style.map('Treeview', background=[('selected', accent)], 
                 foreground=[('selected', '#ffffff')])
        
    def agregar_firma(self):
        """Agregar firma del programador en la esquina inferior derecha"""
        frame_firma = tk.Frame(self.root, bg='#1e1e1e')
        frame_firma.place(relx=1.0, rely=1.0, anchor='se', x=-10, y=-10)
        
        # Sombrerito rojo (emoji)
        label_sombrero = tk.Label(frame_firma, text="🎩", font=('Arial', 16), 
                                 bg='#1e1e1e', fg='#ff4444')
        label_sombrero.pack(side='left', padx=2)
        
        # Nombre del programador
        label_nombre = tk.Label(frame_firma, text="Zprogrammer", 
                               font=('Arial', 9, 'italic'), 
                               bg='#1e1e1e', fg='#888888')
        label_nombre.pack(side='left', padx=2)
        
    def mostrar_ubicacion_db(self):
        """Mostrar la ubicación de la base de datos"""
        db_path = os.path.abspath('inventario.db')
        print(f"\n📁 Base de datos ubicada en: {db_path}\n")
        
    def init_db(self):
        """Inicializar base de datos SQLite"""
        self.conn = sqlite3.connect('inventario.db')
        self.cursor = self.conn.cursor()
        
        # Tabla de productos
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER DEFAULT 0,
                precio_unitario REAL DEFAULT 0
            )
        ''')
        
        # Tabla de ingresos
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS ingresos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                producto_id INTEGER,
                fecha TEXT,
                cantidad INTEGER,
                numero_factura TEXT,
                FOREIGN KEY (producto_id) REFERENCES productos(id)
            )
        ''')
        
        # Tabla de ventas
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                producto_id INTEGER,
                fecha TEXT,
                cantidad INTEGER,
                monto REAL,
                FOREIGN KEY (producto_id) REFERENCES productos(id)
            )
        ''')
        
        self.conn.commit()
        
    def crear_interfaz(self):
        """Crear la interfaz gráfica"""
        # Notebook para pestañas
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Pestaña 1: Productos
        frame_productos = ttk.Frame(notebook)
        notebook.add(frame_productos, text='Productos')
        self.crear_pestaña_productos(frame_productos)
        
        # Pestaña 2: Ingresos
        frame_ingresos = ttk.Frame(notebook)
        notebook.add(frame_ingresos, text='Ingresos')
        self.crear_pestaña_ingresos(frame_ingresos)
        
        # Pestaña 3: Ventas
        frame_ventas = ttk.Frame(notebook)
        notebook.add(frame_ventas, text='Ventas')
        self.crear_pestaña_ventas(frame_ventas)
        
        # Pestaña 4: Reportes
        frame_reportes = ttk.Frame(notebook)
        notebook.add(frame_reportes, text='Reportes')
        self.crear_pestaña_reportes(frame_reportes)
        
        # Pestaña 5: Importar/Exportar
        frame_import_export = ttk.Frame(notebook)
        notebook.add(frame_import_export, text='Importar/Exportar')
        self.crear_pestaña_import_export(frame_import_export)
        
    def crear_pestaña_productos(self, frame):
        """Pestaña para gestionar productos"""
        # Frame superior para agregar productos
        frame_add = ttk.LabelFrame(frame, text="Agregar Nuevo Producto", padding=10)
        frame_add.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_add, text="ID Producto:").grid(row=0, column=0, sticky='w', pady=2)
        self.entry_id = ttk.Entry(frame_add, width=30)
        self.entry_id.grid(row=0, column=1, padx=5, pady=2)
        
        ttk.Label(frame_add, text="Nombre:").grid(row=1, column=0, sticky='w', pady=2)
        self.entry_nombre = ttk.Entry(frame_add, width=30)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=2)
        
        ttk.Label(frame_add, text="Descripción:").grid(row=2, column=0, sticky='w', pady=2)
        self.entry_desc = ttk.Entry(frame_add, width=30)
        self.entry_desc.grid(row=2, column=1, padx=5, pady=2)
        
        ttk.Label(frame_add, text="Precio por Kilo:").grid(row=3, column=0, sticky='w', pady=2)
        self.entry_precio = ttk.Entry(frame_add, width=30)
        self.entry_precio.grid(row=3, column=1, padx=5, pady=2)
        
        ttk.Button(frame_add, text="Agregar Producto", command=self.agregar_producto).grid(row=4, column=0, columnspan=2, pady=10)
        
        # Frame de búsqueda y filtros
        frame_busqueda = ttk.LabelFrame(frame, text="Búsqueda y Filtros", padding=10)
        frame_busqueda.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_busqueda, text="Buscar:").pack(side='left', padx=5)
        self.entry_buscar = ttk.Entry(frame_busqueda, width=30)
        self.entry_buscar.pack(side='left', padx=5)
        self.entry_buscar.bind('<KeyRelease>', lambda e: self.filtrar_productos())
        
        ttk.Label(frame_busqueda, text="Ordenar:").pack(side='left', padx=5)
        self.combo_orden = ttk.Combobox(frame_busqueda, values=['A-Z', 'Z-A', 'Más stock', 'Menos stock'], width=15, state='readonly')
        self.combo_orden.pack(side='left', padx=5)
        self.combo_orden.set('A-Z')
        self.combo_orden.bind('<<ComboboxSelected>>', lambda e: self.filtrar_productos())
        
        ttk.Button(frame_busqueda, text="Limpiar", command=self.limpiar_filtros).pack(side='left', padx=5)
        
        # Lista de productos
        frame_list = ttk.LabelFrame(frame, text="Inventario Actual", padding=10)
        frame_list.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Frame para botones de acción
        frame_botones = ttk.Frame(frame_list)
        frame_botones.pack(fill='x', pady=5)
        
        ttk.Button(frame_botones, text="🗑️ Eliminar Producto", command=self.eliminar_producto).pack(side='left', padx=5)
        ttk.Button(frame_botones, text="🔄 Actualizar Lista", command=self.actualizar_lista_productos).pack(side='left', padx=5)
        
        # Treeview para mostrar productos
        columns = ('ID', 'Nombre', 'Descripción', 'Cantidad', 'Precio/Kg')
        self.tree_productos = ttk.Treeview(frame_list, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.tree_productos.heading(col, text=col)
            self.tree_productos.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(frame_list, orient='vertical', command=self.tree_productos.yview)
        self.tree_productos.configure(yscrollcommand=scrollbar.set)
        
        self.tree_productos.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def crear_pestaña_ingresos(self, frame):
        """Pestaña para registrar ingresos"""
        frame_form = ttk.LabelFrame(frame, text="Registrar Ingreso", padding=10)
        frame_form.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_form, text="Producto:").grid(row=0, column=0, sticky='w', pady=5)
        self.combo_producto_ingreso = ttk.Combobox(frame_form, width=30, state='readonly')
        self.combo_producto_ingreso.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Cantidad:").grid(row=1, column=0, sticky='w', pady=5)
        self.entry_cantidad_ingreso = ttk.Entry(frame_form, width=30)
        self.entry_cantidad_ingreso.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Nº Factura:").grid(row=2, column=0, sticky='w', pady=5)
        self.entry_factura = ttk.Entry(frame_form, width=30)
        self.entry_factura.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Button(frame_form, text="Registrar Ingreso", command=self.registrar_ingreso).grid(row=3, column=0, columnspan=2, pady=10)
        
        # Historial de ingresos
        frame_hist = ttk.LabelFrame(frame, text="Historial de Ingresos", padding=10)
        frame_hist.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'Producto', 'Fecha', 'Cantidad', 'Factura')
        self.tree_ingresos = ttk.Treeview(frame_hist, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.tree_ingresos.heading(col, text=col)
            self.tree_ingresos.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(frame_hist, orient='vertical', command=self.tree_ingresos.yview)
        self.tree_ingresos.configure(yscrollcommand=scrollbar.set)
        
        self.tree_ingresos.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def crear_pestaña_ventas(self, frame):
        """Pestaña para registrar ventas"""
        frame_form = ttk.LabelFrame(frame, text="Registrar Venta", padding=10)
        frame_form.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_form, text="Producto:").grid(row=0, column=0, sticky='w', pady=5)
        self.combo_producto_venta = ttk.Combobox(frame_form, width=30, state='readonly')
        self.combo_producto_venta.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Cantidad:").grid(row=1, column=0, sticky='w', pady=5)
        self.entry_cantidad_venta = ttk.Entry(frame_form, width=30)
        self.entry_cantidad_venta.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Monto:").grid(row=2, column=0, sticky='w', pady=5)
        self.entry_monto = ttk.Entry(frame_form, width=30)
        self.entry_monto.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Button(frame_form, text="Registrar Venta", command=self.registrar_venta).grid(row=3, column=0, columnspan=2, pady=10)
        
        # Historial de ventas
        frame_hist = ttk.LabelFrame(frame, text="Historial de Ventas", padding=10)
        frame_hist.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID Venta', 'Producto', 'Fecha', 'Cantidad', 'Monto')
        self.tree_ventas = ttk.Treeview(frame_hist, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.tree_ventas.heading(col, text=col)
            self.tree_ventas.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(frame_hist, orient='vertical', command=self.tree_ventas.yview)
        self.tree_ventas.configure(yscrollcommand=scrollbar.set)
        
        self.tree_ventas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def crear_pestaña_reportes(self, frame):
        """Pestaña para ver reportes"""
        frame_report = ttk.LabelFrame(frame, text="Resumen de Inventario", padding=10)
        frame_report.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Text widget con tema oscuro
        self.text_reporte = tk.Text(frame_report, height=20, width=80, 
                                   bg='#2d2d2d', fg='#e0e0e0', 
                                   insertbackground='#e0e0e0',
                                   font=('Courier', 10))
        self.text_reporte.pack(fill='both', expand=True)
        
        ttk.Button(frame_report, text="Generar Reporte", command=self.generar_reporte).pack(pady=10)
        
    def crear_pestaña_import_export(self, frame):
        """Pestaña para importar y exportar datos"""
        # Sección de exportación
        frame_export = ttk.LabelFrame(frame, text="📤 Exportar Inventario", padding=20)
        frame_export.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(frame_export, text="Exporta tu inventario a Excel/CSV para respaldo o uso en otro PC", 
                 font=('Arial', 10)).pack(pady=10)
        
        ttk.Button(frame_export, text="📊 Exportar a Excel (CSV)", 
                  command=self.exportar_inventario, width=30).pack(pady=5)
        
        # Sección de importación
        frame_import = ttk.LabelFrame(frame, text="📥 Importar Inventario", padding=20)
        frame_import.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(frame_import, text="Importa un inventario desde un archivo Excel/CSV", 
                 font=('Arial', 10)).pack(pady=10)
        
        ttk.Label(frame_import, text="⚠️ Esto agregará los productos del archivo a tu inventario actual", 
                 foreground='red').pack(pady=5)
        
        ttk.Button(frame_import, text="📁 Importar desde Excel (CSV)", 
                  command=self.importar_inventario, width=30).pack(pady=5)
        
        # Información de ubicación de la base de datos
        frame_info = ttk.LabelFrame(frame, text="📂 Información de Almacenamiento", padding=20)
        frame_info.pack(fill='both', expand=True, padx=10, pady=10)
        
        db_path = os.path.abspath('inventario.db')
        
        info_text = f"""
        📍 Ubicación de la base de datos:
        {db_path}
        
        💡 Consejos:
        • Puedes copiar el archivo 'inventario.db' a otro computador
        • Coloca el archivo en la misma carpeta que inventario.py
        • O usa Exportar/Importar para transferir datos en formato Excel
        """
        
        # Text widget con tema oscuro
        text_info = tk.Text(frame_info, height=8, width=70, wrap='word',
                           bg='#2d2d2d', fg='#e0e0e0', font=('Arial', 9))
        text_info.insert(1.0, info_text)
        text_info.config(state='disabled')
        text_info.pack(pady=10)
        
        ttk.Button(frame_info, text="📋 Copiar Ruta", 
                  command=lambda: self.copiar_al_portapapeles(db_path)).pack(pady=5)
        
    def copiar_al_portapapeles(self, texto):
        """Copiar texto al portapapeles"""
        self.root.clipboard_clear()
        self.root.clipboard_append(texto)
        messagebox.showinfo("Copiado", "Ruta copiada al portapapeles")
        
    def exportar_inventario(self):
        """Exportar inventario a archivo CSV (compatible con Excel)"""
        try:
            archivo = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("Archivo CSV", "*.csv"), ("Todos los archivos", "*.*")],
                initialfile=f"inventario_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            )
            
            if not archivo:
                return
            
            self.cursor.execute('SELECT id, nombre, descripcion, cantidad, precio_unitario FROM productos')
            productos = self.cursor.fetchall()
            
            with open(archivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['ID', 'Nombre', 'Descripcion', 'Cantidad', 'Precio_por_Kilo'])
                writer.writerows(productos)
            
            messagebox.showinfo("Éxito", f"Inventario exportado correctamente a:\n{archivo}\n\nPuedes abrirlo con Excel")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")
            
    def importar_inventario(self):
        """Importar inventario desde archivo CSV"""
        try:
            archivo = filedialog.askopenfilename(
                filetypes=[("Archivo CSV", "*.csv"), ("Todos los archivos", "*.*")]
            )
            
            if not archivo:
                return
            
            with open(archivo, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader)  # Saltar encabezado
                
                productos_importados = 0
                for row in reader:
                    if len(row) >= 5:
                        producto_id = int(row[0]) if row[0] else None
                        nombre = row[1]
                        descripcion = row[2]
                        cantidad = int(row[3]) if row[3] else 0
                        precio = float(row[4]) if row[4] else 0
                        
                        if not producto_id or not nombre:
                            continue
                        
                        # Verificar si el producto ya existe
                        self.cursor.execute('SELECT id, cantidad FROM productos WHERE id = ?', (producto_id,))
                        existe = self.cursor.fetchone()
                        
                        if existe:
                            # Actualizar cantidad si existe
                            self.cursor.execute('UPDATE productos SET cantidad = cantidad + ?, precio_unitario = ? WHERE id = ?',
                                              (cantidad, precio, producto_id))
                        else:
                            # Insertar nuevo producto con ID específico
                            self.cursor.execute('INSERT INTO productos (id, nombre, descripcion, cantidad, precio_unitario) VALUES (?, ?, ?, ?, ?)',
                                              (producto_id, nombre, descripcion, cantidad, precio))
                        
                        productos_importados += 1
                
                self.conn.commit()
                
            messagebox.showinfo("Éxito", f"Se importaron {productos_importados} productos correctamente")
            self.actualizar_lista_productos()
            self.cargar_productos_combo()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al importar: {str(e)}")
            
    def eliminar_producto(self):
        """Eliminar producto seleccionado"""
        seleccion = self.tree_productos.selection()
        
        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona un producto para eliminar")
            return
        
        item = self.tree_productos.item(seleccion[0])
        producto_id = item['values'][0]
        nombre = item['values'][1]
        
        respuesta = messagebox.askyesno("Confirmar", 
                                       f"¿Estás seguro de eliminar el producto:\n'{nombre}'?\n\nEsto también eliminará su historial de ingresos y ventas.")
        
        if respuesta:
            try:
                # Eliminar registros relacionados
                self.cursor.execute('DELETE FROM ingresos WHERE producto_id = ?', (producto_id,))
                self.cursor.execute('DELETE FROM ventas WHERE producto_id = ?', (producto_id,))
                self.cursor.execute('DELETE FROM productos WHERE id = ?', (producto_id,))
                self.conn.commit()
                
                messagebox.showinfo("Éxito", "Producto eliminado correctamente")
                self.actualizar_lista_productos()
                self.cargar_productos_combo()
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al eliminar: {str(e)}")
                
    def filtrar_productos(self):
        """Filtrar y ordenar productos"""
        busqueda = self.entry_buscar.get().lower()
        orden = self.combo_orden.get()
        
        # Limpiar tabla
        for item in self.tree_productos.get_children():
            self.tree_productos.delete(item)
        
        # Construir query con filtros
        query = 'SELECT id, nombre, descripcion, cantidad, precio_unitario FROM productos'
        
        if busqueda:
            query += f" WHERE LOWER(nombre) LIKE '%{busqueda}%' OR LOWER(descripcion) LIKE '%{busqueda}%'"
        
        # Agregar ordenamiento
        if orden == 'A-Z':
            query += ' ORDER BY nombre ASC'
        elif orden == 'Z-A':
            query += ' ORDER BY nombre DESC'
        elif orden == 'Más stock':
            query += ' ORDER BY cantidad DESC'
        elif orden == 'Menos stock':
            query += ' ORDER BY cantidad ASC'
        
        self.cursor.execute(query)
        for row in self.cursor.fetchall():
            self.tree_productos.insert('', 'end', values=row)
            
    def limpiar_filtros(self):
        """Limpiar filtros y búsqueda"""
        self.entry_buscar.delete(0, tk.END)
        self.combo_orden.set('A-Z')
        self.actualizar_lista_productos()
        
    def cargar_productos_combo(self):
        """Cargar productos en los combobox"""
        self.cursor.execute('SELECT id, nombre FROM productos')
        productos = [f"{row[0]} - {row[1]}" for row in self.cursor.fetchall()]
        
        self.combo_producto_ingreso['values'] = productos
        self.combo_producto_venta['values'] = productos
        
    def agregar_producto(self):
        """Agregar un nuevo producto"""
        producto_id = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        desc = self.entry_desc.get().strip()
        precio = self.entry_precio.get().strip()
        
        # Validar que el ID y nombre no estén vacíos
        if not producto_id:
            messagebox.showwarning("Advertencia", "El ID del producto es obligatorio")
            return
            
        if not nombre:
            messagebox.showwarning("Advertencia", "El nombre del producto es obligatorio")
            return
        
        # Validar que el ID sea un número
        try:
            producto_id = int(producto_id)
        except ValueError:
            messagebox.showerror("Error", "El ID debe ser un número entero")
            return
        
        # Verificar si el ID ya existe
        self.cursor.execute('SELECT id FROM productos WHERE id = ?', (producto_id,))
        if self.cursor.fetchone():
            messagebox.showerror("Error", f"Ya existe un producto con el ID {producto_id}")
            return
        
        try:
            precio = float(precio) if precio else 0
        except ValueError:
            messagebox.showerror("Error", "El precio debe ser un número válido")
            return
        
        # Insertar con ID específico
        self.cursor.execute('INSERT INTO productos (id, nombre, descripcion, precio_unitario) VALUES (?, ?, ?, ?)',
                          (producto_id, nombre, desc, precio))
        self.conn.commit()
        
        messagebox.showinfo("Éxito", f"Producto agregado con ID: {producto_id}")
        self.entry_id.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_desc.delete(0, tk.END)
        self.entry_precio.delete(0, tk.END)
        
        self.actualizar_lista_productos()
        self.cargar_productos_combo()
        
    def registrar_ingreso(self):
        """Registrar ingreso de productos"""
        if not self.combo_producto_ingreso.get():
            messagebox.showwarning("Advertencia", "Seleccione un producto")
            return
        
        producto_id = self.combo_producto_ingreso.get().split(' - ')[0]
        cantidad = self.entry_cantidad_ingreso.get().strip()
        factura = self.entry_factura.get().strip()
        
        try:
            cantidad = int(cantidad)
            if cantidad <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número positivo")
            return
        
        fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Registrar ingreso
        self.cursor.execute('INSERT INTO ingresos (producto_id, fecha, cantidad, numero_factura) VALUES (?, ?, ?, ?)',
                          (producto_id, fecha, cantidad, factura))
        
        # Actualizar cantidad en productos
        self.cursor.execute('UPDATE productos SET cantidad = cantidad + ? WHERE id = ?',
                          (cantidad, producto_id))
        
        self.conn.commit()
        
        messagebox.showinfo("Éxito", "Ingreso registrado correctamente")
        self.entry_cantidad_ingreso.delete(0, tk.END)
        self.entry_factura.delete(0, tk.END)
        
        self.actualizar_lista_productos()
        self.actualizar_lista_ingresos()
        
    def registrar_venta(self):
        """Registrar venta de productos"""
        if not self.combo_producto_venta.get():
            messagebox.showwarning("Advertencia", "Seleccione un producto")
            return
        
        producto_id = self.combo_producto_venta.get().split(' - ')[0]
        cantidad = self.entry_cantidad_venta.get().strip()
        monto = self.entry_monto.get().strip()
        
        try:
            cantidad = int(cantidad)
            monto = float(monto)
            if cantidad <= 0 or monto < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Cantidad y monto deben ser números válidos")
            return
        
        # Verificar disponibilidad
        self.cursor.execute('SELECT cantidad FROM productos WHERE id = ?', (producto_id,))
        disponible = self.cursor.fetchone()[0]
        
        if cantidad > disponible:
            messagebox.showerror("Error", f"No hay suficiente inventario. Disponible: {disponible}")
            return
        
        fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Registrar venta
        self.cursor.execute('INSERT INTO ventas (producto_id, fecha, cantidad, monto) VALUES (?, ?, ?, ?)',
                          (producto_id, fecha, cantidad, monto))
        
        # Restar cantidad en productos
        self.cursor.execute('UPDATE productos SET cantidad = cantidad - ? WHERE id = ?',
                          (cantidad, producto_id))
        
        self.conn.commit()
        
        messagebox.showinfo("Éxito", f"Venta registrada. ID Venta: {self.cursor.lastrowid}")
        self.entry_cantidad_venta.delete(0, tk.END)
        self.entry_monto.delete(0, tk.END)
        
        self.actualizar_lista_productos()
        self.actualizar_lista_ventas()
        
    def actualizar_lista_productos(self):
        """Actualizar la lista de productos"""
        for item in self.tree_productos.get_children():
            self.tree_productos.delete(item)
        
        self.cursor.execute('SELECT id, nombre, descripcion, cantidad, precio_unitario FROM productos ORDER BY id ASC')
        for row in self.cursor.fetchall():
            self.tree_productos.insert('', 'end', values=row)
            
    def actualizar_lista_ingresos(self):
        """Actualizar historial de ingresos"""
        for item in self.tree_ingresos.get_children():
            self.tree_ingresos.delete(item)
        
        self.cursor.execute('''
            SELECT i.id, p.nombre, i.fecha, i.cantidad, i.numero_factura
            FROM ingresos i
            JOIN productos p ON i.producto_id = p.id
            ORDER BY i.fecha DESC
        ''')
        for row in self.cursor.fetchall():
            self.tree_ingresos.insert('', 'end', values=row)
            
    def actualizar_lista_ventas(self):
        """Actualizar historial de ventas"""
        for item in self.tree_ventas.get_children():
            self.tree_ventas.delete(item)
        
        self.cursor.execute('''
            SELECT v.id, p.nombre, v.fecha, v.cantidad, v.monto
            FROM ventas v
            JOIN productos p ON v.producto_id = p.id
            ORDER BY v.fecha DESC
        ''')
        for row in self.cursor.fetchall():
            self.tree_ventas.insert('', 'end', values=row)
        
    def generar_reporte(self):
        """Generar reporte general"""
        self.text_reporte.delete(1.0, tk.END)
        
        reporte = "=== REPORTE DE INVENTARIO ===\n\n"
        reporte += f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        self.cursor.execute('SELECT COUNT(*) FROM productos')
        total_productos = self.cursor.fetchone()[0]
        reporte += f"Total de productos: {total_productos}\n\n"
        
        self.cursor.execute('SELECT SUM(cantidad) FROM productos')
        total_unidades = self.cursor.fetchone()[0] or 0
        reporte += f"Total unidades en inventario: {total_unidades}\n\n"
        
        self.cursor.execute('SELECT SUM(monto) FROM ventas')
        total_ventas = self.cursor.fetchone()[0] or 0
        reporte += f"Total en ventas: ${total_ventas:.2f}\n\n"
        
        reporte += "--- Productos con bajo inventario (menos de 10 unidades) ---\n"
        self.cursor.execute('SELECT nombre, cantidad FROM productos WHERE cantidad < 10')
        for row in self.cursor.fetchall():
            reporte += f"  • {row[0]}: {row[1]} unidades\n"
        
        self.text_reporte.insert(1.0, reporte)
        
    def __del__(self):
        """Cerrar conexión al destruir el objeto"""
        if hasattr(self, 'conn'):
            self.conn.close()

if __name__ == '__main__':
    root = tk.Tk()
    app = SistemaInventario(root)
    root.mainloop()