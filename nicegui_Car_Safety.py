import os
from nicegui import ui

columns = [
    {'name': 'Name', 'label': 'Car Name', 'field': 'name', 'required': True, 'align': 'left'},
    {'name': 'Variants', 'label': 'Variant', 'field': 'Variant', 'required': True},
    {'name': 'Type', 'label': 'Type', 'field': 'Type', 'sortable': True},
    {'name': 'Adult Rating', 'label': 'Adult Passenger Rating\n(Score Out of 32)', 'field': 'Adult Rating', 'sortable': True},
    {'name': 'Child Rating', 'label': 'Child Passenger Rating\n(Score out of 49)', 'field': 'Child Rating', 'sortable': True},
    {'name': 'Rating Date', 'label': 'Rating Publish Date', 'field': 'Rating Date', 'sortable': True},
    {'name': 'Source', 'label': 'Source\nFor more details', 'field': 'Source', 'sortable': False}
]

rows = [
    {'name': 'TATA – Punch.ev 2026', 'Variant': '(All variants 2026)', 'Type': 'SUV', 'Adult Rating': '5 Stars(31.09)', 'Child Rating': '5 Stars(45.00)', 'Rating Date': 'May 2026', 'Source': 'https://www.bncap.in/vehicle/tata-punch-ev-2026/'},
    {'name': 'MARUTI – BREZZA', 'Variant': '(All variants 2026)', 'Type': 'SUV', 'Adult Rating': '5 Stars(30.41)', 'Child Rating': '5 Stars(43.00)', 'Rating Date': 'June 2026', 'Source': 'https://www.bncap.in/vehicle/maruti-brezza/'},
    {'name': 'NISSAN – TEKTON', 'Variant': '(All variants 2026)', 'Type': 'SUV', 'Adult Rating': '5 Stars(30.49)', 'Child Rating': '5 Stars(45.00)', 'Rating Date': 'June 2026', 'Source': 'https://www.bncap.in/vehicle/nissan-tekton/'},
    {'name': 'RENAULT – DUSTER', 'Variant': '(All variants 2026)', 'Type': 'SUV', 'Adult Rating': '5 Stars(30.49)', 'Child Rating': '5 Stars(45.00)', 'Rating Date': 'Mar 2026', 'Source': 'https://www.bncap.in/vehicle/renault-duster/'},
    {'name': 'HYUNDAI – VENUE', 'Variant': '(All variants 2026)', 'Type': 'Station Wagon', 'Adult Rating': '5 Stars (31.15)', 'Child Rating': '5 Stars (44.46)', 'Rating Date': 'Feb 2026', 'Source': 'https://www.bncap.in/vehicle/hyundai-venue/'},
    {'name': 'KIA – SELTOS', 'Variant': '(All variants 2026)', 'Type': 'SUV', 'Adult Rating': '5 Stars (31.70)', 'Child Rating': '5 Stars (45.00)', 'Rating Date': 'Mar 2026', 'Source': 'https://www.bncap.in/vehicle/kia-seltos/'},
    {'name': 'TATA – SIERRA', 'Variant': '(All variants 2026)', 'Type': 'SUV', 'Adult Rating': '5 Stars (31.14)', 'Child Rating': '5 Stars (44.73)', 'Rating Date': 'Feb 2026', 'Source': 'https://www.bncap.in/vehicle/tata-sierra/'},
    {'name': 'VINFAST – VF6', 'Variant': '(All variants 2026)', 'Type': 'SUV', 'Adult Rating': '5 Stars (27.13)', 'Child Rating': '5 Stars (44.41)', 'Rating Date': 'Nov 2025', 'Source': 'https://www.bncap.in/vehicle/vinfast-vf6/'},
    {'name': 'VINFAST – VF7', 'Variant': '(All variants 2026)', 'Type': 'SUV', 'Adult Rating': '5 Stars (28.54)', 'Child Rating': '5 Stars (45.25)', 'Rating Date': 'Nov 2025', 'Source': 'https://www.bncap.in/vehicle/vinfast-vf7/'},
    {'name': 'TATA – PUNCH', 'Variant': '(All variants 2026)', 'Type': 'Compact SUV', 'Adult Rating': '5 Stars (30.58)', 'Child Rating': '5 Stars (45.00)', 'Rating Date': 'Feb 2026', 'Source': 'https://www.bncap.in/vehicle/tata-punch/'},
    {'name': 'MARUTI SUZUKI – e VITARA', 'Variant': '(All variants 2025)', 'Type': 'SUV', 'Adult Rating': '5 Stars (31.49)', 'Child Rating': '5 Stars (43.00)', 'Rating Date': 'Sep 2025', 'Source': 'https://www.bncap.in/vehicle/maruti-suzuki-e-vitara/'},
    {'name': 'CITROEN – C3 AIRCROSS', 'Variant': '(All variants 2025)', 'Type': 'SUV', 'Adult Rating': '5 Stars (27.05)', 'Child Rating': '4 Stars (40.00)', 'Rating Date': 'July 2025', 'Source': 'https://www.bncap.in/vehicle/citroen-c3-aircross-5-seater/'},
    {'name': 'HONDA – AMAZE 3RD GEN', 'Variant': '(All variants 2025)', 'Type': 'SUV', 'Adult Rating': '5 Stars (28.33)', 'Child Rating': '4 Stars (40.81)', 'Rating Date': 'Oct 2025', 'Source': 'https://www.bncap.in/vehicle/honda-amaze-3rd-gen/'},
    {'name': 'MARUTI SUZUKI – INVICTO', 'Variant': '(All variants 2025)', 'Type': 'MPV', 'Adult Rating': '5 Stars (30.43)', 'Child Rating': '5 Stars (45.00)', 'Rating Date': 'July 2025', 'Source': 'https://www.bncap.in/vehicle/maruti-suzuki-invicto/'},
    {'name': 'TATA ALTROZ', 'Variant': '(All variants 2025)', 'Type': 'Hatchback', 'Adult Rating': '5 Stars (29.65)', 'Child Rating': '5 Stars (44.90)', 'Rating Date': 'Aug 2025', 'Source': 'https://www.bncap.in/vehicle/tata-altroz/'},
    {'name': 'MARUTI SUZUKI – VICTORIS', 'Variant': '(All variants 2025)', 'Type': 'SUV', 'Adult Rating': '5 Stars (31.66)', 'Child Rating': '5 Stars (43.00)', 'Rating Date': 'Aug 2025', 'Source': 'https://www.bncap.in/vehicle/maruti-suzuki-victoris/'},
    {'name': 'TOYOTA – INNOVA HYCROSS', 'Variant': '(All variants 2025)', 'Type': 'SUV', 'Adult Rating': '5 Stars (30.47)', 'Child Rating': '5 Stars (45.00)', 'Rating Date': 'Apr 2025', 'Source': 'https://www.bncap.in/vehicle/toyota-innova-hycross/'},
    {'name': 'TATA – HARRIER.EV', 'Variant': '(All variants 2025)', 'Type': 'SUV', 'Adult Rating': '5 Stars (32.00)', 'Child Rating': '5 Stars (45.00)', 'Rating Date': 'May 2025', 'Source': 'https://www.bncap.in/vehicle/tata-harrier-ev/'},
    {'name': 'MARUTI – DZIRE – GASOLINE', 'Variant': '(All variants 2025)', 'Type': 'Sedan', 'Adult Rating': '5 Stars (29.46)', 'Child Rating': '5 Stars (41.57)', 'Rating Date': 'Feb 2025', 'Source': 'https://www.bncap.in/vehicle/maruti-dzire-gasoline/'},
    {'name': 'MARUTI-BALENO-GASOLINE (6 AB)', 'Variant': '(All variants 2025)', 'Type': 'Hatchback', 'Adult Rating': '4 Stars (26.52)', 'Child Rating': '3 Stars (34.81)', 'Rating Date': 'Apr 2024', 'Source': 'https://www.bncap.in/vehicle/maruti-baleno-gasoline-6-airbags/'},
    {'name': 'MARUTI-BALENO-GASOLINE (2 AB)', 'Variant': '(All variants 2025)', 'Type': 'Hatchback', 'Adult Rating': '4 Stars (24.04)', 'Child Rating': '3 Stars (34.81)', 'Rating Date': 'Apr 2024', 'Source': 'https://www.bncap.in/vehicle/maruti-baleno-gasoline-2-airbags/'},
    {'name': 'KIA-SYROS', 'Variant': '(All variants 2025)', 'Type': 'SUV', 'Adult Rating': '5 Stars (30.21)', 'Child Rating': '5 Stars (44.42)', 'Rating Date': 'Feb 2025', 'Source': 'https://www.bncap.in/vehicle/kia-syros/'},
]

# Google Tag (gtag.js) - Replace G-XXXXXXXXXX with your actual Measurement ID
ui.add_head_html('''
    <!-- Global site tag (gtag.js) - Google Analytics -->
   <script async src="https://www.googletagmanager.com/gtag/js?id=G-TFTFXNX6HG"></script>
    <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());

    gtag('config', 'G-TFTFXNX6HG');
    </script>
''')

ui.add_css('''
    .big-table { background-color: #fffaf0 !important; }
    .big-table th { 
        font-size: 18px !important; 
        background-color: #fdf5e6 !important; 
        border-bottom: 2px solid #f0ead6 !important;
        white-space: pre-wrap !important;
    }
    .big-table td { font-size: 14px !important; white-space: nowrap !important; }
    .big-table tbody tr:nth-child(even) {
        background-color: #fff9e6;
    }
    .big-table tbody tr:hover {
        background-color: #f5f5dc !important;
    }
    .header-text {
        background: linear-gradient(90deg, #1a237e 0%, #0d47a1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        width: 100%;
    }
''')

with ui.column().classes('w-full items-center justify-center').style('min-height: 100vh'):
    with ui.card().classes('w-full q-pa-lg rounded-xl shadow-2xl'):
        ui.label('Bharat/India Cars Safety Ratings').classes('text-h3 font-extrabold q-mb-lg header-text')
        
        table = ui.table(columns=columns, rows=rows, row_key='name').classes('w-full big-table')
        table.props('flat bordered table-header-class="text-weight-bold text-grey-8" row-hover')
        
        table.add_slot('body-cell-Source', '''
            <q-td :props="props">
                <a v-if="props.value" :href="props.value" target="_blank" style="color: #1976d2; text-decoration: none; font-weight: bold;">Bharat NCAP</a>
                <span v-else>-</span>
            </q-td>
        ''')

        with table.add_slot('top-right'):
            search = ui.input(placeholder='Search...').props('outlined rounded dense').classes('w-64')
            with search.add_slot('append'):
                ui.icon('search')
            table.bind_filter_from(search, 'value')

ui.run(title='Bharat/India Car Safety Ratings', host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))