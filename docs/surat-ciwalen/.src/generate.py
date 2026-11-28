#!/usr/bin/env python3
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

OUT = os.path.expanduser("~/workspace/your_files/surat-permohonan-informasi-ciwalen/surat-permohonan-informasi-publik-desa-ciwalen.docx")

doc = Document()

# Core properties
doc.core_properties.title = "Surat Permohonan Informasi Publik Desa Ciwalen"
doc.core_properties.subject = "Permohonan Informasi Publik kepada Pemerintah Desa Ciwalen"
doc.core_properties.author = "Pemohon — Warga Desa Ciwalen"
doc.core_properties.keywords = "informasi publik, Desa Ciwalen, APBDes, PPID Desa"

# Page setup A4
for section in doc.sections:
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.2)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)
    section.header_distance = Cm(1.2)
    section.footer_distance = Cm(1.2)

style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11.5)
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing = 1.15
# Ensure east asian / cs fonts
rPr = style.element.get_or_add_rPr()
rFonts = rPr.find(qn('w:rFonts'))
if rFonts is None:
    rFonts = parse_xml(f'<w:rFonts {nsdecls("w")}/>')
    rPr.append(rFonts)

def set_font(run, name='Calibri', size=11.5, bold=False, italic=False, underline=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.underline = underline
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="{name}" w:hAnsi="{name}" w:cs="{name}"/>')
        rPr.append(rFonts)
    else:
        rFonts.set(qn('w:ascii'), name)
        rFonts.set(qn('w:hAnsi'), name)

def para(text="", align=WD_ALIGN_PARAGRAPH.LEFT, size=11.5, bold=False, italic=False,
         space_after=6, space_before=0, line_spacing=1.15, name='Calibri', underline=False):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = line_spacing
    p.paragraph_format.widow_control = True
    if text:
        r = p.add_run(text)
        set_font(r, name=name, size=size, bold=bold, italic=italic, underline=underline)
    return p

def add_para_mixed(parts, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, space_before=0, line_spacing=1.15, left_indent=None, first_line_indent=None):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = line_spacing
    if left_indent is not None:
        p.paragraph_format.left_indent = Cm(left_indent)
    if first_line_indent is not None:
        p.paragraph_format.first_line_indent = Cm(first_line_indent)
    for text, kwargs in parts:
        r = p.add_run(text)
        set_font(r, **kwargs)
    return p

def add_horizontal_line():
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.space_before = Pt(2)
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        '  <w:bottom w:val="single" w:sz="6" w:space="1" w:color="1B3A5C"/>'
        '</w:pBdr>'
    )
    pPr.append(pBdr)
    return p

# === FOOTER ===
section = doc.sections[0]
footer = section.footer
footer.is_linked_to_previous = False
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("Surat Permohonan Informasi Publik  •  Desa Ciwalen, Kecamatan Dayeuhluhur, Kabupaten Cilacap  •  Simpan tanda terima / bukti penyerahan surat ini")
set_font(r, size=7.5, color="6B7280", italic=True)
fp.paragraph_format.space_before = Pt(4)

# === HEADER KEPEMIMPINAN / TEMPAT TANGGAL ===
para("Ciwalen, [tanggal: …… November 2026]", align=WD_ALIGN_PARAGRAPH.RIGHT, size=11.5, space_after=14)

# Title
p = para("SURAT PERMOHONAN INFORMASI PUBLIK", align=WD_ALIGN_PARAGRAPH.CENTER, size=14, bold=True, space_after=2, name='Calibri')
# subtitle line
para("Pemerintah Desa Ciwalen — Kecamatan Dayeuhluhur, Kabupaten Cilacap", align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, italic=True, space_after=4)
add_horizontal_line()

# Nomor block as table for stable alignment
table = doc.add_table(rows=1, cols=2)
table.autofit = False
table.columns[0].width = Cm(3.2)
table.columns[1].width = Cm(12.8)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
labels = [("Nomor", ":  [diisi pemohon / nomor surat pribadi, bila ada]"),
          ("Lampiran", ":  1 (satu) berkas — fotokopi KTP pemohon"),
          ("Perihal", ":  Permohonan Informasi Publik dan Salinan Dokumen Desa Ciwalen")]
# first row already exists, add more
for i in range(2):
    table.add_row()
for idx, (label, val) in enumerate(labels):
    c0 = table.cell(idx, 0)
    c1 = table.cell(idx, 1)
    for cell, txt, is_bold in [(c0, label, True), (c1, val, False)]:
        cell.vertical_alignment = 1
        pp = cell.paragraphs[0]
        pp.paragraph_format.space_after = Pt(1)
        pp.paragraph_format.space_before = Pt(1)
        rr = pp.add_run(txt)
        # Perihal bold value
        b = is_bold or (idx == 2 and cell is c1)
        set_font(rr, size=11, bold=b)
    # remove borders
    for cell in [c0, c1]:
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:left w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:bottom w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:right w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:insideH w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:insideV w:val="nil" w:sz="0" w:space="0" w:color="auto"/></w:tcBorders>')
        tcPr.append(tcBorders)

para("", space_after=8)

# Addressee
para("Kepada Yth.", align=WD_ALIGN_PARAGRAPH.LEFT, size=11.5, space_after=1)
para("Bapak/Ibu Kepala Desa Ciwalen", align=WD_ALIGN_PARAGRAPH.LEFT, size=11.5, bold=True, space_after=1)
para("selaku Pejabat Pengelola Informasi dan Dokumentasi (PPID) Desa / Atasan PPID Desa Ciwalen", align=WD_ALIGN_PARAGRAPH.LEFT, size=11.5, space_after=1)
para("di Kantor Desa Ciwalen", align=WD_ALIGN_PARAGRAPH.LEFT, size=11.5, space_after=1)
para("Kecamatan Dayeuhluhur, Kabupaten Cilacap", align=WD_ALIGN_PARAGRAPH.LEFT, size=11.5, space_after=10)

para("Dengan hormat,", align=WD_ALIGN_PARAGRAPH.LEFT, size=11.5, space_after=6)

# Pembuka + dasar hukum
add_para_mixed([
    ("Saya yang bertanda tangan di bawah ini, warga Desa Ciwalen, dengan ini mengajukan permohonan informasi publik dan salinan dokumen kepada Pemerintah Desa Ciwalen. Permohonan ini diajukan dalam rangka melaksanakan hak warga negara untuk memperoleh informasi publik, sekaligus sebagai bentuk partisipasi dan pengawasan masyarakat terhadap penyelenggaraan pemerintahan dan pembangunan desa.", dict(size=11.5)),
], space_after=6)
add_para_mixed([
    ("Permohonan ini didasarkan pada: (1) Undang-Undang Nomor 14 Tahun 2008 tentang Keterbukaan Informasi Publik; (2) Undang-Undang Nomor 6 Tahun 2014 tentang Desa; (3) Peraturan Komisi Informasi Nomor 1 Tahun 2018 tentang Standar Layanan Informasi Publik Desa; dan (4) Peraturan Menteri Dalam Negeri Nomor 20 Tahun 2018 tentang Pengelolaan Keuangan Desa, khususnya mengenai transparansi Anggaran Pendapatan dan Belanja Desa (APBDes).", dict(size=11.5)),
], space_after=8)

# Identitas pemohon heading
para("Identitas Pemohon", size=11.5, bold=True, space_after=4, space_before=4)
# Identity table
itable = doc.add_table(rows=5, cols=2)
itable.autofit = False
itable.columns[0].width = Cm(4.2)
itable.columns[1].width = Cm(11.8)
itable.alignment = WD_TABLE_ALIGNMENT.CENTER
ident = [
    ("Nama lengkap", "[Nama Lengkap]"),
    ("Nomor Induk Kependudukan (NIK)", "[NIK]"),
    ("Alamat", "[Alamat lengkap di Desa Ciwalen, Kecamatan Dayeuhluhur, Kabupaten Cilacap]"),
    ("Pekerjaan", "[Pekerjaan — diisi bila diperlukan]"),
    ("Nomor telepon / HP", "[No. HP]"),
]
for idx, (label, val) in enumerate(ident):
    for j, txt in enumerate([label, ":  " + val]):
        cell = itable.cell(idx, j)
        pp = cell.paragraphs[0]
        pp.paragraph_format.space_after = Pt(2)
        pp.paragraph_format.space_before = Pt(2)
        rr = pp.add_run(txt)
        set_font(rr, size=11, bold=(j==0))
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:left w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:bottom w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:right w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:insideH w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:insideV w:val="nil" w:sz="0" w:space="0" w:color="auto"/></w:tcBorders>')
        tcPr.append(tcBorders)

para("", space_after=4)
add_para_mixed([
    ("Adapun informasi dan dokumen yang saya mohon adalah sebagai berikut:", dict(size=11.5)),
], align=WD_ALIGN_PARAGRAPH.LEFT, space_after=6)

def group_heading(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_font(r, size=11.5, bold=True, color="1B3A5C")
    return p

def numbered_items(items, start=1):
    # Use real list numbering via List Number style per item, restarting handled visually by grouping
    # python-docx List Number continues; we will use manual approach with real style but set text explicitly
    # Instead use paragraph with List Number style
    for it in items:
        p = doc.add_paragraph(style='List Number')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.left_indent = Cm(0.9)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        r = p.add_run(it)
        set_font(r, size=11.5)
    # Note: numbering will continue across groups in Word; acceptable as continuous 1-20 list

# A
group_heading("A.  Status Usulan Bantuan Keuangan Khusus (Bansus) — Jalan RW 03–RW 04")
numbered_items([
    "Informasi mengenai status usulan bantuan keuangan khusus (bansus) untuk perbaikan jalan penghubung RW 04–RW 03 Desa Ciwalen — terkait aduan LaporGub nomor LGMB81459404 — meliputi: apakah usulan telah diajukan kepada Pemerintah Kabupaten Cilacap, tanggal dan nomor surat pengajuannya, serta tahapannya saat ini (diterima, masuk daftar prioritas, disetujui, atau ditolak).",
    "Informasi mengenai panjang ruas jalan, perkiraan biaya (rencana anggaran biaya), dan sumber pendanaan yang diusulkan untuk perbaikan jalan penghubung RW 04–RW 03 tersebut.",
    "Informasi mengenai usulan bansus lain dari Desa Ciwalen untuk Tahun Anggaran 2027, apabila ada, beserta peruntukan dan statusnya.",
])

# B
group_heading("B.  Rencana Kerja dan Anggaran Desa — RKPDes dan APBDes 2026–2027")
numbered_items([
    "Salinan Peraturan Desa tentang Rencana Kerja Pemerintah Desa (RKPDes) Desa Ciwalen Tahun 2027 beserta lampirannya, termasuk daftar kegiatan prioritasnya, dan keterangan apakah perbaikan jalan RW 03–RW 04 serta jalan Lapang Ciwalen–Cirateun tercantum di dalamnya.",
    "Salinan Peraturan Desa tentang Anggaran Pendapatan dan Belanja Desa (APBDes) Desa Ciwalen Tahun Anggaran 2026 dan Tahun Anggaran 2027 (apabila telah ditetapkan) beserta lampiran rincian pendapatan, belanja per bidang, dan pembiayaannya; apabila APBDes 2027 belum ditetapkan, mohon informasi mengenai tahap penyusunannya dan perkiraan waktu penetapannya.",
    "Informasi mengenai besaran pagu Dana Desa Desa Ciwalen Tahun 2027 dan rinciannya, termasuk bagian untuk Koperasi Desa Merah Putih dan bagian reguler, serta besaran Alokasi Dana Desa (ADD) Tahun 2027, termasuk anggaran Bidang Pelaksanaan Pembangunan Desa, khususnya untuk pembangunan dan pemeliharaan jalan.",
])

# C
group_heading("C.  Jalan Kabupaten (Jalan PU) — Ruas Lapang Ciwalen–Cirateun")
numbered_items([
    "Informasi mengenai status ruas jalan dari Lapangan Ciwalen (Desa Ciwalen) menuju Dusun Cirateun, Desa Matenggeng, Kecamatan Dayeuhluhur: apakah ruas tersebut tercatat sebagai jalan kabupaten dalam Surat Keputusan Bupati Cilacap Nomor 620/346/17/2023, dan apa nama/nomor ruas resminya.",
    "Informasi mengenai apakah Pemerintah Desa Ciwalen pernah menyampaikan surat atau usulan kepada Dinas Pekerjaan Umum dan Penataan Ruang (PUPR) Kabupaten Cilacap mengenai ruas jalan tersebut, dan apakah ruas itu telah ditanyakan atau diusulkan untuk masuk dalam program Rekonstruksi/Rehabilitasi Jalan Tahun 2027.",
])

# D
group_heading("D.  Program Kabupaten Cilacap Tahun 2027 yang Menyangkut Desa Ciwalen")
numbered_items([
    "Informasi mengenai apakah Desa Ciwalen termasuk dalam program beasiswa \u201cSatu Desa Satu Sarjana\u201d Tahun 2027, beserta persyaratan dan tata cara pendaftarannya bagi warga Desa Ciwalen.",
    "Informasi mengenai program Pemerintah Kabupaten Cilacap lainnya yang akan dilaksanakan di Desa Ciwalen pada Tahun 2027 (antara lain bantuan keuangan, TNI Manunggal Membangun Desa/TMMD, dan program pembangunan lainnya), serta apakah Desa Ciwalen termasuk desa penyelenggara Pemilihan Kepala Desa (Pilkades) Tahun 2026/2027.",
])

# E
group_heading("E.  Bantuan Sosial dan Koperasi Desa Merah Putih")
numbered_items([
    "Informasi mengenai status pemutakhiran data penerima bantuan sosial di Desa Ciwalen dalam Data Tunggal Sosial dan Ekonomi Nasional (DTSEN, sebelumnya DTKS) setelah evaluasi pada November 2026, termasuk apakah terdapat warga Desa Ciwalen yang kehilangan kepesertaan Penerima Bantuan Iuran (PBI) Jaminan Kesehatan atau bantuan sosial lain akibat perubahan/pergeseran desil, serta mekanisme pengusulan kembali.",
    "Informasi mengenai tata cara dan titik layanan pengajuan Program Keluarga Harapan (PKH) dan Bantuan Pangan Non-Tunai (BPNT) bagi warga Desa Ciwalen melalui Pemerintah Desa, termasuk keberadaan dan peran Agen Perlinsos di desa.",
    "Informasi mengenai status pembentukan dan operasional Koperasi Desa Merah Putih Desa Ciwalen, meliputi apakah telah terbentuk, susunan pengurus secara garis besar, jenis usaha yang dijalankan, dan sumber pembiayaannya.",
])

# F
group_heading("F.  Transparansi dan Dokumen Pendukung")
numbered_items([
    "Salinan atau foto infografis APBDes Desa Ciwalen Tahun Anggaran 2026 dan Tahun Anggaran 2027 yang dipasang pada papan informasi desa, beserta informasi mengenai media publikasi resmi Pemerintah Desa Ciwalen (papan informasi, laman web, atau media lain) tempat dokumen APBDes, RKPDes, dan realisasi anggaran dapat diakses oleh warga.",
])

# Bentuk, tujuan, biaya
para("Bentuk Informasi, Tujuan Penggunaan, dan Biaya", size=11.5, bold=True, space_after=4, space_before=10)
add_para_mixed([
    ("Bentuk yang dimohon: ", dict(size=11.5, bold=True)),
    ("salinan fotokopi dan/atau salinan digital (hasil pindai/PDF yang dikirim melalui WhatsApp atau surat elektronik, apabila tersedia) dari dokumen-dokumen di atas. Apabila suatu dokumen belum tersedia atau belum ditetapkan, saya mohon pemberitahuan tertulis mengenai hal tersebut beserta alasannya.", dict(size=11.5)),
], space_after=6)
add_para_mixed([
    ("Tujuan penggunaan: ", dict(size=11.5, bold=True)),
    ("untuk diketahui sendiri oleh pemohon selaku warga Desa Ciwalen, sebagai bahan partisipasi dan pengawasan masyarakat terhadap perencanaan, penganggaran, dan pembangunan desa, serta tidak untuk diperjualbelikan.", dict(size=11.5)),
], space_after=6)
add_para_mixed([
    ("Biaya: ", dict(size=11.5, bold=True)),
    ("saya bersedia menanggung biaya penggandaan/penyalinan dokumen sesuai ketentuan Undang-Undang Nomor 14 Tahun 2008, sepanjang biaya tersebut diberitahukan terlebih dahulu dan disertai rincian yang wajar.", dict(size=11.5)),
], space_after=8)

# Penutup
add_para_mixed([
    ("Sesuai Pasal 22 Undang-Undang Nomor 14 Tahun 2008, badan publik wajib menyampaikan pemberitahuan tertulis mengenai diterima atau ditolaknya permohonan ini paling lambat 10 (sepuluh) hari kerja sejak permohonan diterima, yang dapat diperpanjang paling lambat 7 (tujuh) hari kerja berikutnya dengan pemberitahuan tertulis. Sehubungan dengan itu, saya mohon jawaban dan tindak lanjut atas permohonan ini dalam tenggat waktu tersebut. Saya juga mohon tanda terima/bukti penerimaan surat ini pada saat penyerahan.", dict(size=11.5)),
], space_after=6)
add_para_mixed([
    ("Demikian permohonan ini saya sampaikan dengan sebenar-benarnya. Atas perhatian, keterbukaan, dan kerja sama Bapak/Ibu, saya ucapkan terima kasih.", dict(size=11.5)),
], space_after=14)

# Signature block - right aligned table for neatness
sig_table = doc.add_table(rows=1, cols=2)
sig_table.autofit = False
sig_table.columns[0].width = Cm(8.0)
sig_table.columns[1].width = Cm(8.0)
sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
c_left = sig_table.cell(0, 0)
c_right = sig_table.cell(0, 1)
for cell in [c_left, c_right]:
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:left w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:bottom w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:right w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:insideH w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:insideV w:val="nil" w:sz="0" w:space="0" w:color="auto"/></w:tcBorders>')
    tcPr.append(tcBorders)
# right cell content
pp = c_right.paragraphs[0]
pp.alignment = WD_ALIGN_PARAGRAPH.LEFT
for txt, b in [("Hormat saya,", False), ("Pemohon,", False)]:
    pp2 = c_right.add_paragraph() if txt.startswith("Pemohon") else pp
    pp2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pp2.paragraph_format.space_after = Pt(1)
    rr = pp2.add_run(txt)
    set_font(rr, size=11.5, bold=False)
# space for signature
for _ in range(3):
    sp = c_right.add_paragraph()
    sp.paragraph_format.space_after = Pt(2)
    rr = sp.add_run("")
    set_font(rr, size=11.5)
pn = c_right.add_paragraph()
pn.paragraph_format.space_after = Pt(1)
rr = pn.add_run("[Nama Lengkap]")
set_font(rr, size=11.5, bold=True, underline=True)
pn2 = c_right.add_paragraph()
pn2.paragraph_format.space_after = Pt(1)
rr = pn2.add_run("Catatan: bubuhkan meterai Rp10.000 apabila diperlukan oleh instansi penerima.")
set_font(rr, size=8.5, italic=True, color="6B7280")

para("", space_after=8)
add_horizontal_line()

# Lampiran & catatan penyerahan
para("Lampiran dan Catatan Penyerahan", size=11, bold=True, space_after=4)
bullets = [
    "Lampiran yang disertakan: fotokopi Kartu Tanda Penduduk (KTP) pemohon — 1 (satu) lembar.",
    "Buat surat ini dalam rangkap 2 (dua): satu rangkap untuk Pemerintah Desa Ciwalen, satu rangkap untuk arsip pemohon sebagai bukti penyerahan — minta stempel, tanda tangan penerima, nama petugas, dan tanggal pada rangkap arsip.",
    "Apabila jawaban tidak diterima dalam tenggat waktu Pasal 22 Undang-Undang Nomor 14 Tahun 2008, pemohon dapat mengajukan keberatan kepada atasan PPID dan, apabila diperlukan, sengketa informasi kepada Komisi Informasi Provinsi Jawa Tengah sesuai ketentuan yang berlaku.",
]
for b in bullets:
    p = doc.add_paragraph(style='List Bullet')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(0.9)
    p.paragraph_format.first_line_indent = Cm(-0.45)
    r = p.add_run(b)
    set_font(r, size=10)

para("Tembusan (apabila diperlukan):", size=10, bold=True, space_before=8, space_after=2)
tems = [
    "1.  Camat Dayeuhluhur selaku pembina Pemerintah Desa Ciwalen;",
    "2.  Badan Permusyawaratan Desa (BPD) Desa Ciwalen;",
    "3.  Arsip pemohon.",
]
for t in tems:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.left_indent = Cm(0.5)
    r = p.add_run(t)
    set_font(r, size=10)

doc.save(OUT)
print(f"Saved to {OUT}")
