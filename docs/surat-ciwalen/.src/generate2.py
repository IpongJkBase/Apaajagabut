#!/usr/bin/env python3
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os
OUT=os.path.expanduser("~/workspace/your_files/surat-permohonan-informasi-ciwalen/surat-permohonan-informasi-publik-desa-ciwalen.docx")
doc=Document()
doc.core_properties.title="Surat Permohonan Informasi Publik Desa Ciwalen"
doc.core_properties.subject="Permohonan Informasi Publik kepada Pemerintah Desa Ciwalen"
doc.core_properties.author="Pemohon — Warga Desa Ciwalen"
for s in doc.sections:
    s.page_width=Cm(21.0); s.page_height=Cm(29.7)
    s.top_margin=Cm(1.9); s.bottom_margin=Cm(1.8); s.left_margin=Cm(2.4); s.right_margin=Cm(2.4)
    s.header_distance=Cm(1.0); s.footer_distance=Cm(1.0)
st=doc.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(11)
st.paragraph_format.space_after=Pt(4); st.paragraph_format.line_spacing=1.07
def sf(r,size=11,bold=False,italic=False,underline=False,color=None):
    r.font.name='Calibri'; r.font.size=Pt(size); r.font.bold=bold; r.font.italic=italic; r.font.underline=underline
    if color: r.font.color.rgb=RGBColor.from_string(color)
    rPr=r._element.get_or_add_rPr(); rf=rPr.find(qn('w:rFonts'))
    if rf is None:
        rf=parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Calibri" w:hAnsi="Calibri"/>'); rPr.append(rf)
def P(text="",align=WD_ALIGN_PARAGRAPH.LEFT,size=11,bold=False,italic=False,after=4,before=0,underline=False,color=None,indent=None):
    p=doc.add_paragraph(); p.alignment=align; p.paragraph_format.space_after=Pt(after); p.paragraph_format.space_before=Pt(before); p.paragraph_format.line_spacing=1.07
    if indent is not None: p.paragraph_format.left_indent=Cm(indent)
    if text:
        r=p.add_run(text); sf(r,size=size,bold=bold,italic=italic,underline=underline,color=color)
    return p
def M(parts,align=WD_ALIGN_PARAGRAPH.JUSTIFY,after=4,before=0):
    p=doc.add_paragraph(); p.alignment=align; p.paragraph_format.space_after=Pt(after); p.paragraph_format.space_before=Pt(before); p.paragraph_format.line_spacing=1.07
    for t,kw in parts:
        r=p.add_run(t); sf(r,**kw)
    return p
def line():
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(8); p.paragraph_format.space_before=Pt(1)
    pPr=p._p.get_or_add_pPr(); b=parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="1" w:color="1B3A5C"/></w:pBdr>'); pPr.append(b); return p
def noborder(cell):
    tcPr=cell._tc.get_or_add_tcPr(); tb=parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:left w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:bottom w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:right w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:insideH w:val="nil" w:sz="0" w:space="0" w:color="auto"/><w:insideV w:val="nil" w:sz="0" w:space="0" w:color="auto"/></w:tcBorders>'); tcPr.append(tb)
# footer
f=doc.sections[0].footer; f.is_linked_to_previous=False
fp=f.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=fp.add_run("Surat Permohonan Informasi Publik  •  Desa Ciwalen, Kecamatan Dayeuhluhur, Kabupaten Cilacap  •  Simpan tanda terima surat ini"); sf(r,size=7.5,italic=True,color="6B7280")
# header
P("Ciwalen, [tanggal: …… November 2026]",align=WD_ALIGN_PARAGRAPH.RIGHT,after=10)
P("SURAT PERMOHONAN INFORMASI PUBLIK",align=WD_ALIGN_PARAGRAPH.CENTER,size=13.5,bold=True,after=1)
P("Pemerintah Desa Ciwalen — Kecamatan Dayeuhluhur, Kabupaten Cilacap",align=WD_ALIGN_PARAGRAPH.CENTER,size=9,italic=True,after=2)
line()
# nomor table
t=doc.add_table(rows=3,cols=2); t.autofit=False; t.columns[0].width=Cm(2.6); t.columns[1].width=Cm(13.6); t.alignment=WD_TABLE_ALIGNMENT.CENTER
rows=[("Nomor",":  [diisi pemohon / nomor surat pribadi, bila ada]",False),("Lampiran",":  1 (satu) berkas — fotokopi KTP pemohon",False),("Perihal",":  Permohonan Informasi Publik dan Salinan Dokumen Desa Ciwalen",True)]
for i,(a,b,bold) in enumerate(rows):
    for j,txt in enumerate([a,b]):
        c=t.cell(i,j); noborder(c); pp=c.paragraphs[0]; pp.paragraph_format.space_after=Pt(1); pp.paragraph_format.space_before=Pt(1)
        rr=pp.add_run(txt); sf(rr,size=10.5,bold=(j==0 or bold))
P("",after=6)
P("Kepada Yth.",after=0)
P("Bapak/Ibu Kepala Desa Ciwalen",bold=True,after=0)
P("selaku Pejabat Pengelola Informasi dan Dokumentasi (PPID) Desa / Atasan PPID Desa Ciwalen",after=0)
P("di Kantor Desa Ciwalen",after=0)
P("Kecamatan Dayeuhluhur, Kabupaten Cilacap",after=8)
P("Dengan hormat,",after=4)
M([("Saya yang bertanda tangan di bawah ini, warga Desa Ciwalen, dengan ini mengajukan permohonan informasi publik dan salinan dokumen kepada Pemerintah Desa Ciwalen, dalam rangka melaksanakan hak warga negara untuk memperoleh informasi publik serta sebagai bentuk partisipasi dan pengawasan masyarakat terhadap penyelenggaraan pemerintahan dan pembangunan desa.",dict(size=11))],after=4)
M([("Permohonan ini didasarkan pada: (1) Undang-Undang Nomor 14 Tahun 2008 tentang Keterbukaan Informasi Publik; (2) Undang-Undang Nomor 6 Tahun 2014 tentang Desa; (3) Peraturan Komisi Informasi Nomor 1 Tahun 2018 tentang Standar Layanan Informasi Publik Desa; dan (4) Peraturan Menteri Dalam Negeri Nomor 20 Tahun 2018 tentang Pengelolaan Keuangan Desa, khususnya mengenai transparansi Anggaran Pendapatan dan Belanja Desa (APBDes).",dict(size=11))],after=6)
P("Identitas Pemohon",bold=True,after=2,before=2)
it=doc.add_table(rows=5,cols=2); it.autofit=False; it.columns[0].width=Cm(5.0); it.columns[1].width=Cm(11.2); it.alignment=WD_TABLE_ALIGNMENT.CENTER
ident=[("Nama lengkap","[Nama Lengkap]"),("Nomor Induk Kependudukan (NIK)","[NIK]"),("Alamat","[Alamat lengkap di Desa Ciwalen, Kecamatan Dayeuhluhur, Kabupaten Cilacap]"),("Pekerjaan","[Pekerjaan — diisi bila diperlukan]"),("Nomor telepon / HP","[No. HP]")]
for i,(a,b) in enumerate(ident):
    for j,txt in enumerate([a,":  "+b]):
        c=it.cell(i,j); noborder(c); pp=c.paragraphs[0]; pp.paragraph_format.space_after=Pt(1); pp.paragraph_format.space_before=Pt(1)
        rr=pp.add_run(txt); sf(rr,size=10.5,bold=(j==0))
P("Adapun informasi dan dokumen yang saya mohon adalah sebagai berikut:",align=WD_ALIGN_PARAGRAPH.LEFT,after=4,before=6)
def GH(text):
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(7); p.paragraph_format.space_after=Pt(2); p.paragraph_format.keep_with_next=True
    r=p.add_run(text); sf(r,size=11,bold=True,color="1B3A5C"); return p
def ITEMS(items):
    for itx in items:
        p=doc.add_paragraph(style='List Number'); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.space_after=Pt(2); p.paragraph_format.line_spacing=1.07; p.paragraph_format.left_indent=Cm(0.85); p.paragraph_format.first_line_indent=Cm(-0.45)
        r=p.add_run(itx); sf(r,size=11)
GH("A.  Status Usulan Bantuan Keuangan Khusus (Bansus) — Jalan RW 03–RW 04")
ITEMS([
 "Apakah usulan bansus perbaikan jalan penghubung RW 04–RW 03 — terkait aduan LaporGub nomor LGMB81459404 — sudah diajukan kepada Pemerintah Kabupaten Cilacap? Mohon informasi tanggal dan nomor surat pengajuannya.",
 "Tahapan usulan bansus tersebut saat ini: sudah diterima Dinas Pemberdayaan Masyarakat dan Desa (PMD), masuk daftar prioritas, disetujui, atau ditolak.",
 "Panjang ruas jalan penghubung RW 04–RW 03 dan perkiraan biaya yang diusulkan untuk perbaikannya.",
 "Apabila usulan belum diajukan, kendala yang dihadapi dan rencana waktu pengajuannya.",
 "Usulan bansus lain dari Desa Ciwalen untuk Tahun Anggaran 2027, apabila ada, beserta peruntukan dan statusnya.",
])
GH("B.  Rencana Kerja dan Anggaran Desa — RKPDes dan APBDes 2027")
ITEMS([
 "Kegiatan prioritas dalam Rencana Kerja Pemerintah Desa (RKPDes) Desa Ciwalen Tahun 2027, dan apakah perbaikan jalan RW 03–RW 04 serta ruas jalan Pamujaan–Madusari masuk di dalamnya; mohon salinan Peraturan Desa tentang RKPDes 2027 beserta lampirannya.",
 "Kapan RKPDes 2027 ditetapkan dan berapa nomor Peraturan Desanya.",
 "Salinan Peraturan Desa tentang APBDes Desa Ciwalen Tahun Anggaran 2026 dan Tahun Anggaran 2027 beserta lampiran rincian pendapatan, belanja per bidang, dan pembiayaannya; apabila APBDes 2027 belum ditetapkan, mohon informasi tahap penyusunannya, perkiraan waktu penetapannya, serta total pendapatan dan belanjanya.",
 "Pagu Dana Desa Tahun 2027 untuk Desa Ciwalen dan rinciannya, termasuk bagian untuk Koperasi Desa Merah Putih dan bagian reguler.",
 "Besaran Alokasi Dana Desa (ADD) Tahun 2027 untuk Desa Ciwalen dan anggaran Bidang Pelaksanaan Pembangunan Desa, khususnya untuk pembangunan dan pemeliharaan jalan.",
])
GH("C.  Jalan Kabupaten (Jalan PU) — Ruas Pamujaan–Madusari")
ITEMS([
 "Apakah ruas jalan Pamujaan–Madusari — jalan kabupaten penghubung Desa Ciwalen, Kecamatan Dayeuhluhur, dengan Desa Madusari, Kecamatan Wanareja — masuk dalam program Rekonstruksi/Rehabilitasi Jalan Dinas Pekerjaan Umum dan Penataan Ruang (PUPR) Kabupaten Cilacap Tahun Anggaran 2027? Apabila sudah, mohon informasi jenis pekerjaan, lokasi dan panjang ruas yang ditangani, serta pagu anggarannya; apabila belum, mohon informasi alasannya.",
 "Bagaimana status perencanaan ruas jalan Pamujaan–Madusari tersebut: apakah sudah tercantum dalam Rencana Kerja (Renja) dan/atau Dokumen Pelaksanaan Anggaran (DPA) Dinas PUPR Kabupaten Cilacap Tahun Anggaran 2027? Mohon pula informasi nomor ruas dan status kewenangannya (jalan kabupaten, jalan desa, atau status lainnya) menurut Surat Keputusan Bupati Cilacap Nomor 620/346/17/2023, serta nama ruas resminya apabila berbeda.",
 "Apakah Pemerintah Desa Ciwalen pernah mengirim surat atau usulan kepada Dinas PUPR Kabupaten Cilacap mengenai perbaikan ruas jalan Pamujaan–Madusari tersebut? Apabila pernah, mohon salinan surat/usulan dimaksud beserta informasi tanggal dan nomor suratnya, serta tindak lanjut atau jawaban dari Dinas PUPR; apabila belum pernah, mohon informasi kendala dan rencana pengusulannya.",
])
GH("D.  Program Kabupaten Cilacap Tahun 2027")
ITEMS([
 "Apakah Desa Ciwalen termasuk dalam program beasiswa \u201cSatu Desa Satu Sarjana\u201d Tahun 2027? Mohon informasi persyaratan dan tata cara pendaftarannya bagi warga Desa Ciwalen.",
 "Program Pemerintah Kabupaten Cilacap lain yang akan dilaksanakan di Desa Ciwalen pada Tahun 2027, antara lain bantuan keuangan dan TNI Manunggal Membangun Desa (TMMD).",
 "Apakah Desa Ciwalen termasuk desa penyelenggara Pemilihan Kepala Desa (Pilkades) Tahun 2026/2027?",
])
GH("E.  Bantuan Sosial dan Koperasi Desa Merah Putih")
ITEMS([
 "Status pemutakhiran data warga Desa Ciwalen dalam Data Tunggal Sosial dan Ekonomi Nasional (DTSEN, sebelumnya DTKS) setelah evaluasi November 2026, termasuk apakah ada warga yang kehilangan kepesertaan Penerima Bantuan Iuran (PBI) Jaminan Kesehatan atau bantuan sosial lain akibat pergeseran desil, serta mekanisme pengusulan kembali.",
 "Tata cara pengajuan Program Keluarga Harapan (PKH) dan Bantuan Pangan Non-Tunai (BPNT) bagi warga melalui Pemerintah Desa, termasuk titik layanan dan keberadaan Agen Perlinsos di Desa Ciwalen.",
 "Status pembentukan dan operasional Koperasi Desa Merah Putih Desa Ciwalen, termasuk apakah sudah terbentuk dan beroperasi, jenis usaha yang dijalankan, dan sumber pembiayaannya.",
])
GH("F.  Transparansi dan Dokumen Pendukung")
ITEMS([
 "Salinan atau foto infografis APBDes Desa Ciwalen Tahun Anggaran 2026 dan Tahun Anggaran 2027 serta Peraturan Desa tentang APBDes-nya, dan informasi media publikasi resmi Pemerintah Desa tempat dokumen tersebut dapat diakses warga.",
])
P("Bentuk Informasi, Tujuan Penggunaan, dan Biaya",bold=True,after=2,before=8)
M([("Bentuk yang dimohon: ",dict(size=11,bold=True)),("salinan fotokopi dan/atau salinan digital (hasil pindai/PDF, dikirim melalui WhatsApp atau surat elektronik apabila tersedia). Apabila suatu dokumen belum tersedia atau belum ditetapkan, saya mohon pemberitahuan tertulis beserta alasannya.",dict(size=11))],after=3)
M([("Tujuan penggunaan: ",dict(size=11,bold=True)),("untuk diketahui sendiri oleh pemohon selaku warga Desa Ciwalen, sebagai bahan partisipasi dan pengawasan masyarakat terhadap perencanaan, penganggaran, dan pembangunan desa, dan tidak untuk diperjualbelikan.",dict(size=11))],after=3)
M([("Biaya: ",dict(size=11,bold=True)),("saya bersedia menanggung biaya penggandaan/penyalinan dokumen sesuai Undang-Undang Nomor 14 Tahun 2008, sepanjang biayanya diberitahukan terlebih dahulu disertai rincian yang wajar.",dict(size=11))],after=6)
M([("Sesuai Pasal 22 Undang-Undang Nomor 14 Tahun 2008, badan publik wajib menyampaikan pemberitahuan tertulis mengenai diterima atau ditolaknya permohonan ini paling lambat 10 (sepuluh) hari kerja sejak permohonan diterima, yang dapat diperpanjang paling lambat 7 (tujuh) hari kerja berikutnya dengan pemberitahuan tertulis. Saya mohon jawaban dalam tenggat tersebut, serta tanda terima/bukti penerimaan pada saat surat ini diserahkan.",dict(size=11))],after=3)
M([("Demikian permohonan ini saya sampaikan dengan sebenar-benarnya. Atas perhatian, keterbukaan, dan kerja sama Bapak/Ibu, saya ucapkan terima kasih.",dict(size=11))],after=10)
# signature - indented block
for txt,b,u in [("Hormat saya,",False,False),("Pemohon,",False,False)]:
    P(txt,after=0,indent=9.5)
P("",after=22,indent=9.5)
P("[Nama Lengkap]",bold=True,underline=True,after=0,indent=9.5)
P("Catatan: bubuhkan meterai Rp10.000 bila diperlukan.",size=8.5,italic=True,color="6B7280",after=8,indent=9.5)
line()
P("Lampiran dan Catatan Penyerahan",size=10.5,bold=True,after=2)
for b in [
 "Lampiran yang disertakan: fotokopi Kartu Tanda Penduduk (KTP) pemohon — 1 (satu) lembar.",
 "Buat surat ini dalam rangkap 2 (dua): satu rangkap untuk Pemerintah Desa Ciwalen, satu rangkap untuk arsip pemohon — minta stempel, tanda tangan penerima, nama petugas, dan tanggal pada rangkap arsip.",
 "Apabila jawaban tidak diterima dalam tenggat Pasal 22 Undang-Undang Nomor 14 Tahun 2008, pemohon dapat mengajukan keberatan kepada atasan PPID dan, apabila diperlukan, sengketa informasi kepada Komisi Informasi Provinsi Jawa Tengah sesuai ketentuan yang berlaku.",
]:
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.space_after=Pt(2); p.paragraph_format.left_indent=Cm(0.6); p.paragraph_format.first_line_indent=Cm(-0.35)
    r=p.add_run("•   "+b); sf(r,size=9.5)
P("Tembusan (apabila diperlukan):",size=9.5,bold=True,before=6,after=1)
for t in ["1.   Camat Dayeuhluhur selaku pembina Pemerintah Desa Ciwalen;","2.   Badan Permusyawaratan Desa (BPD) Desa Ciwalen;","3.   Arsip pemohon."]:
    P(t,size=9.5,after=0,indent=0.5)
doc.save(OUT); print("Saved",OUT)
