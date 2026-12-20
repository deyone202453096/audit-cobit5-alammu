import streamlit as st
from datetime import date
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm

st.set_page_config(page_title='Form Audit COBIT 5', layout='wide')

P = 'aliz_'

DOMAINS = {
'EDM – Evaluate, Direct and Monitor': [
'Apakah tujuan pengelolaan TI telah diselaraskan dengan tujuan perusahaan?',
'Apakah kebijakan tata kelola TI ditetapkan dan dikomunikasikan kepada pihak terkait?',
'Apakah tanggung jawab dan wewenang pengelolaan TI ditentukan secara jelas?',
'Apakah risiko utama terkait sistem dan dokumen digital dievaluasi oleh manajemen?',
'Apakah manajemen memantau kinerja pengelolaan TI untuk menentukan arahan perbaikan?'],
'APO – Align, Plan and Organize': [
'Apakah perencanaan strategis TI mendukung digitalisasi dan preservasi arsip?',
'Apakah kebutuhan SDM dan kompetensi pengelola TI telah direncanakan?',
'Apakah anggaran pengelolaan, pemeliharaan, dan pengembangan SI direncanakan?',
'Apakah kebijakan keamanan informasi dan pengelolaan data telah disusun?',
'Apakah risiko TI diidentifikasi dan rencana penanganannya disusun?'],
'BAI – Build, Acquire and Implement': [
'Apakah kebutuhan sistem dianalisis sebelum pengembangan atau pengadaan solusi TI?',
'Apakah pengadaan/pengembangan aplikasi berdasarkan kebutuhan yang disetujui?',
'Apakah sistem atau perubahan aplikasi diuji sebelum diterapkan secara operasional?',
'Apakah implementasi, perubahan, dan konfigurasi sistem didokumentasikan?',
'Apakah evaluasi pascaimplementasi dilakukan untuk menilai kesesuaian sistem?'],
'DSS – Deliver, Service and Support': [
'Apakah operasional SI dilaksanakan berdasarkan prosedur yang ditetapkan?',
'Apakah gangguan dan insiden dicatat, diklasifikasikan, dan ditindaklanjuti?',
'Apakah pencadangan dokumen dan data digital dilakukan secara berkala?',
'Apakah prosedur pemulihan data tersedia dan diuji secara berkala?',
'Apakah akses pengguna, keamanan operasional, dan dukungan pengguna dikelola?'],
'MEA – Monitor, Evaluate and Assess': [
'Apakah kinerja SI dipantau menggunakan indikator yang telah ditentukan?',
'Apakah kepatuhan terhadap kebijakan dan prosedur TI dievaluasi berkala?',
'Apakah pengendalian keamanan informasi diperiksa untuk menemukan kelemahan?',
'Apakah hasil pemantauan dan evaluasi SI didokumentasikan dalam laporan?',
'Apakah rekomendasi evaluasi diberi penanggung jawab dan dipantau penyelesaiannya?']}
LABELS={1:'Sangat Buruk',2:'Buruk',3:'Cukup',4:'Baik',5:'Sangat Baik'}

def kategori(rata):
    return LABELS[min(5, max(1, int(rata + 0.5)))]

def pdf_report(company, auditor, audit_date, notes, scores):
    out=BytesIO(); styles=getSampleStyleSheet()
    doc=SimpleDocTemplate(out,pagesize=A4,leftMargin=1.5*cm,rightMargin=1.5*cm,topMargin=1.5*cm,bottomMargin=1.5*cm)
    story=[Paragraph('LAPORAN FORMULIR AUDIT SISTEM INFORMASI',styles['Title']),Paragraph('Kerangka Kerja COBIT 5 — Lima Domain',styles['Heading2']),Spacer(1,8),
    Paragraph(f'<b>Perusahaan:</b> {company}',styles['BodyText']),Paragraph(f'<b>Auditor/Pengisi:</b> {auditor or "Belum diisi"}',styles['BodyText']),Paragraph(f'<b>Tanggal:</b> {audit_date}',styles['BodyText']),Spacer(1,8),
    Paragraph('Catatan: skor ini berasal dari isian pengguna untuk tugas akademik/simulasi, bukan hasil audit nyata dan bukan pernyataan kondisi aktual perusahaan.',styles['BodyText']),Spacer(1,10)]
    rows=[['Domain','Skor','Rata-rata','Kategori']]; total_all=0
    for d,qs in DOMAINS.items():
        total=sum(scores[d]); avg=total/5; total_all+=total
        rows.append([d.split(' – ')[0],f'{total}/25',f'{avg:.1f}',kategori(avg)])
    avgall=total_all/25; rows.append(['Total',f'{total_all}/125',f'{avgall:.1f}',kategori(avgall)])
    table=Table(rows,colWidths=[4*cm,2.3*cm,2.5*cm,4*cm],repeatRows=1)
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.lightblue),('GRID',(0,0),(-1,-1),.5,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('FONTSIZE',(0,0),(-1,-1),8),('PADDING',(0,0),(-1,-1),5)]))
    story += [Paragraph('Rekapitulasi',styles['Heading2']),table,Spacer(1,10)]
    for d,qs in DOMAINS.items():
        story.append(Paragraph(d,styles['Heading2']))
        data=[['No.','Pertanyaan pemeriksaan','Skor','Kategori']]
        for i,q in enumerate(qs):
            s=scores[d][i]; data.append([str(i+1),q,str(s),LABELS[s]])
        t=Table(data,colWidths=[.7*cm,9.2*cm,1.2*cm,3*cm],repeatRows=1)
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.lightblue),('GRID',(0,0),(-1,-1),.4,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('FONTSIZE',(0,0),(-1,-1),7.5),('PADDING',(0,0),(-1,-1),4)]))
        story.extend([t,Spacer(1,8)])
    if notes:
        story.extend([Paragraph('Catatan pengisi',styles['Heading2']),Paragraph(notes.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;'),styles['BodyText'])])
    doc.build(story); return out.getvalue()

st.title('Formulir Audit Sistem Informasi — COBIT 5')
st.write('Objek rancangan: PT Aliz Dinamika. Lima domain, masing-masing lima komponen pemeriksaan.')
st.warning('Isi sebagai simulasi akademik. Jangan menyatakan skor sebagai hasil audit nyata. Skala 1–5 ini bukan pengukuran kapabilitas proses resmi COBIT 5.')
company=st.text_input('Nama perusahaan','PT Aliz Dinamika',key=P+'company')
auditor=st.text_input('Nama auditor/pengisi',key=P+'auditor')
audit_date=st.date_input('Tanggal pengisian',date.today(),key=P+'date')
if P+'scores' not in st.session_state: st.session_state[P+'scores']={d:[3]*5 for d in DOMAINS}
scores=st.session_state[P+'scores']
for domain, questions in DOMAINS.items():
    with st.expander(domain,expanded=True):
        for i,q in enumerate(questions):
            st.markdown(f'**Komponen {i+1}.** {q}')
            scores[domain][i]=st.radio('Pilih skor',[1,2,3,4,5],format_func=lambda x:f'{x} — {LABELS[x]}',horizontal=True,key=f'{P}item_{list(DOMAINS).index(domain)}_{i}',label_visibility='collapsed')
notes=st.text_area('Catatan tambahan (opsional)',key=P+'notes')
st.subheader('Rekapitulasi nilai')
recap=[]; grand=0
for d in DOMAINS:
    val=sum(scores[d]); grand+=val
    recap.append({'Domain':d,'Skor':f'{val}/25','Rata-rata':f'{val/5:.1f}','Kategori':kategori(val/5)})
st.dataframe(recap,use_container_width=True,hide_index=True)
st.metric('Rata-rata keseluruhan',f'{grand/25:.1f}/5 — {kategori(grand/25)}')
result=pdf_report(company,auditor,audit_date.strftime('%d-%m-%Y'),notes,scores)
st.download_button('Unduh Laporan Audit (PDF)',result,'Laporan_Audit_COBIT5_PT_Aliz_Dinamika.pdf','application/pdf')
