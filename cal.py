import weasyprint

html_content = """<!DOCTYPE html>
<html dir="rtl" lang="ar">
<head>
<meta charset="UTF-8">
<style>
    @page {
        size: A4;
        margin: 15mm 15mm;
        background-color: #ffffff;
        @bottom-center {
            content: "صفحة " counter(page);
            font-family: "DejaVu Sans", Arial, sans-serif;
            font-size: 9pt;
            color: #7f8c8d;
        }
    }
    body {
        font-family: "DejaVu Sans", Arial, sans-serif;
        font-size: 10pt;
        color: #2c3e50;
        line-height: 1.5;
        margin: 0;
        padding: 0;
    }
    *, *::before, *::after { box-sizing: border-box; }
    h1 { text-align: center; font-size: 18pt; margin-bottom: 5px; text-transform: uppercase; border-bottom: 2px solid #2c3e50; padding-bottom: 5px;}
    h2 { font-size: 12pt; background-color: #ecf0f1; padding: 6px 12px; border-right: 4px solid #34495e; margin-top: 20px; page-break-after: avoid; }
    h3 { font-size: 11pt; color: #2980b9; margin-top: 15px; margin-bottom: 8px; page-break-after: avoid; }
    .header-info { display: table; width: 100%; margin-bottom: 15px; font-weight: bold; }
    .header-info > div { display: table-cell; width: 50%; }
    .profile-grid { display: block; margin-bottom: 15px; }
    .profile-grid div { margin-bottom: 8px; }
    .line { border-bottom: 1px solid #34495e; display: inline-block; }
    table { width: 100%; border-collapse: collapse; margin-bottom: 15px; page-break-inside: auto; }
    tr { page-break-inside: avoid; page-break-after: auto; }
    th, td { border: 1px solid #bdc3c7; padding: 10px; vertical-align: top; }
    th { background-color: #f7f9fa; font-weight: bold; text-align: right; }
    .col-1 { width: 25%; }
    .col-2 { width: 45%; }
    .col-3 { width: 30%; }
    .bold { font-weight: bold; }
    .notes-area { height: 250px; border: 1px solid #bdc3c7; padding: 10px; background-color: #fdfdfd; margin-top: 10px; }
    ul { margin: 0; padding-inline-start: 20px; list-style-type: none; }
    li { margin-bottom: 4px; }
</style>
</head>
<body>
    <h1>تقييم لياقة وزن الجسم</h1>
    <div class="header-info">
        <div>التاريخ: <span class="line" style="width: 150px;"></span></div>
        <div>تم التقييم بواسطة: <span class="line" style="width: 150px;"></span></div>
    </div>

    <h3 style="text-align: center; color: #2c3e50; font-size: 13pt;">التشخيص الأولي والفحص الأساسي</h3>

    <h2>| 1. ملف المتدرب</h2>
    <div class="profile-grid">
        <div>الاسم الكامل: <span class="line" style="width: 300px;"></span> العمر: <span class="line" style="width: 80px;"></span> البلد: <span class="line" style="width: 120px;"></span></div>
        <div>الطول والوزن: <span class="line" style="width: 200px;"></span></div>
        <div>الإصابات / الحالات الطبية: <span class="line" style="width: 400px;"></span></div>
        <div>الأهداف الأساسية: <span class="line" style="width: 450px;"></span></div>
    </div>

    <h2>2. المرونة وحركة المفاصل (الحركية)</h2>
    <p>يتحقق هذا القسم من صحة المفاصل وحدود الحركة لضمان إمكانية أداء التمارين بأمان دون التسبب في إصابة.</p>
    <table>
        <tr>
            <th class="col-1">المفصل / نمط الحركة</th>
            <th class="col-2">كيفية الاختبار</th>
            <th class="col-3">نتيجة الفحص</th>
        </tr>
        <tr>
            <td><span class="bold">مرونة المعصم</span><br><br><span style="font-size:9pt; color:#555;">حاسمة لتمارين الضغط والوقوف على اليدين</span></td>
            <td>ضع راحتي يديك مسطحتين على الأرض مع توجيه الأصابع للأمام. أمِل كتفيك للأمام متجاوزاً أصابعك دون السماح لكعب يدك بالارتفاع. الهدف هو الوصول إلى زاوية مريحة تتجاوز 90 درجة دون ألم.</td>
            <td>
                <ul>
                    <li>&#9744; ممتاز: يتحرك لأكثر من 90 درجة بسهولة</li>
                    <li>&#9744; مشدود: لا يمكن الانحناء براحة</li>
                    <li>&#9744; الشعور بألم أو وخز</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">الوصول بالكتف فوق الرأس</span><br><br><span style="font-size:9pt; color:#555;">حاسمة لتمارين العقلة والعمل فوق الرأس</span></td>
            <td>قف بحيث يكون كعباك، وأردافك، وأعلى ظهرك، ورأسك مسطحين تماماً مقابل الحائط. حاول رفع ذراعيك المستقيمتين فوق رأسك لتلمس الحائط بإبهاميك دون تقويس أسفل ظهرك أو إبراز أضلاعك.</td>
            <td>
                <ul>
                    <li>&#9744; كامل: الإبهامان يلمسان الحائط بسهولة</li>
                    <li>&#9744; محدود: يتقوس أسفل الظهر</li>
                    <li>&#9744; شد شديد / تيبس في الكتفين</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">مرونة أعلى الظهر</span><br><br><span style="font-size:9pt; color:#555;">حاسمة للوضعية الجيدة والانحناءات للخلف</span></td>
            <td>استلقِ على ظهرك فوق أسطوانة تدليك (فوم رولر) موضوعة تحت مستوى منتصف الظهر. أبقِ يديك خلف رأسك وحاول السماح لأعلى ظهرك بالتقوس براحة فوق الأسطوانة دون تقويس أسفل ظهرك بشكل مفرط.</td>
            <td>
                <ul>
                    <li>&#9744; مرن: ينحني العمود الفقري العلوي بسلاسة</li>
                    <li>&#9744; متصلب: يبدو أعلى الظهر صلباً</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">فحص القرفصاء العميقة</span><br><br><span style="font-size:9pt; color:#555;">حاسمة لميكانيكا الجزء السفلي من الجسم</span></td>
            <td>قف مع المباعدة بين القدمين بعرض الكتفين وانزل في قرفصاء عميقة وكاملة. تحقق مما إذا كان الكعبان يظلان على الأرض أو إذا كان الصدر ينخفض للأمام بشكل مفرط.</td>
            <td>
                <ul>
                    <li>&#9744; جيد: قرفصاء عميقة، الكعبان مسطحان</li>
                    <li>&#9744; شد في الكاحل: يرتفع الكعبان</li>
                    <li>&#9744; شد في الورك/الظهر: يميل للأمام بشكل كبير</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">مرونة أوتار الركبة</span><br><br><span style="font-size:9pt; color:#555;">الجزء الخلفي من الساق</span></td>
            <td>استلقِ بشكل مسطح على ظهرك. أبقِ إحدى ساقيك مستقيمة على الأرض بينما ترفع الساق الأخرى المستقيمة للأعلى نحو السقف لأقصى حد ممكن دون ثني أي من الركبتين.</td>
            <td>
                <ul>
                    <li>&#9744; جيد: تصل إلى 80&deg; إلى 90&deg; (عمودي)</li>
                    <li>&#9744; مشدود: تتوقف قبل الوصول للوضع العمودي بكثير</li>
                    <li>&#9744; مشدود جداً: لا يمكن تجاوز 45 درجة</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">مرونة الورك والفخذ</span><br><br><span style="font-size:9pt; color:#555;">الجزء الأمامي من الوركين</span></td>
            <td>خذ خطوة في وضعية اندفاع طويلة مع إراحة ركبتك الخلفية على الأرض. اقبض عضلات الألوية وادفع وركيك للأمام بلطف مع الحفاظ على استقامة الجزء العلوي من جسمك.</td>
            <td>
                <ul>
                    <li>&#9744; جيد: تمدد سلس في الجزء الأمامي من الورك</li>
                    <li>&#9744; مشدود: مقيد للغاية / وخز</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">دوران الكتف</span><br><br><span style="font-size:9pt; color:#555;">الوصول خلف الظهر</span></td>
            <td>مد إحدى ذراعيك فوق كتفك والذراع الأخرى لأعلى ظهرك. حاول أن تجعل أطراف أصابعك تتلامس خلف أعلى ظهرك. اختبر كلا الجانبين.</td>
            <td>
                <ul>
                    <li>&#9744; جيد: تتلامس الأصابع أو تتداخل</li>
                    <li>&#9744; مشدود: فجوة كبيرة بين اليدين</li>
                    <li>&#9744; غير متساوٍ: أحد الجانبين مشدود أكثر بكثير</li>
                </ul>
            </td>
        </tr>
    </table>

    <h2>3. تقييم القوة الأساسية (الأساسيات)</h2>
    <p>تؤسس هذه الاختبارات خط الأساس للقوة البدنية الحالية. إذا تعذر أداء التمرين الأساسي بأمان، استخدم النسخة الأسهل المدرجة (التدرج العكسي).</p>
    
    <h3>سحب الجزء العلوي من الجسم</h3>
    <table>
        <tr>
            <th class="col-1">التمرين</th>
            <th class="col-2">كيفية الأداء / النسخة الأسهل</th>
            <th class="col-3">النتيجة وفحص النموذج (الأداء)</th>
        </tr>
        <tr>
            <td><span class="bold">السحب العمودي</span><br><br>العقلة القياسية</td>
            <td>ابدأ من التعلق التام بأذرع مستقيمة تماماً، وراحتا اليدين متجهتان للخارج. اسحب نفسك للأعلى حتى يتجاوز ذقنك العقلة تماماً دون التأرجح أو ركل ساقيك.<br><br><span class="bold">النسخة الأسهل:</span> تجديف بوزن الجسم على عارضة منخفضة (عقلة أسترالية).</td>
            <td>
                <span class="bold">الحد الأقصى للتكرارات: <span class="line" style="width:40px;"></span></span><br><br>
                <ul>
                    <li>&#9744; أداء مثالي</li>
                    <li>&#9744; حركة جزئية فقط</li>
                    <li>&#9744; استخدم التأرجح / الزخم</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">السحب الأفقي</span><br><br>التجديف بوزن الجسم</td>
            <td>تعلق أسفل عارضة منخفضة أو حلقات جمباز مع فرد ساقيك للأمام ووضع كعبيك على الأرض. أبقِ جسمك مستقيماً كاللوح الخشبي واسحب صدرك للأعلى ليلامس العارضة.<br><br><span class="bold">النسخة الأسهل:</span> اثنِ ركبتيك وضع قدميك مسطحتين على الأرض.</td>
            <td>
                <span class="bold">الحد الأقصى للتكرارات: <span class="line" style="width:40px;"></span></span><br><br>
                <ul>
                    <li>&#9744; أداء مثالي</li>
                    <li>&#9744; تدلي الوركين</li>
                    <li>&#9744; لم يتمكن من لمس العارضة/الحلقات</li>
                </ul>
            </td>
        </tr>
    </table>

    <h3>دفع الجزء العلوي من الجسم</h3>
    <table>
        <tr>
            <th class="col-1">التمرين</th>
            <th class="col-2">كيفية الأداء / النسخة الأسهل</th>
            <th class="col-3">النتيجة وفحص النموذج (الأداء)</th>
        </tr>
        <tr>
            <td><span class="bold">الدفع الأفقي</span><br><br>تمرين الضغط القياسي</td>
            <td>ابدأ في وضعية البلانك المستقيم. اخفض صدرك حتى يصبح على بعد حوالي بوصة من الأرض، ثم ادفع للأعلى حتى يتم قفل كوعيك بالكامل. حافظ على شد العضلات الأساسية دون تدلي الوركين.<br><br><span class="bold">النسخة الأسهل:</span> ضع يديك مرتفعتين على مقعد أو صندوق.</td>
            <td>
                <span class="bold">الحد الأقصى للتكرارات: <span class="line" style="width:40px;"></span></span><br><br>
                <ul>
                    <li>&#9744; أداء مثالي</li>
                    <li>&#9744; تدلي الوركين / ارتخاء العضلات الأساسية</li>
                    <li>&#9744; اتساع المرفقين للخارج بشكل مفرط (>45 درجة)</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">الدفع العمودي</span><br><br>الغطس على المتوازي</td>
            <td>ادعم وزن جسمك على عارضتين متوازيتين. اخفض نفسك بتحكم حتى تنخفض كتفاك قليلاً أسفل كوعيك (زاوية 90 درجة)، ثم ادفع للأعلى للعودة لأذرع مستقيمة.<br><br><span class="bold">النسخة الأسهل:</span> الغطس على المقعد (القدمان تستندان على الأرض).</td>
            <td>
                <span class="bold">الحد الأقصى للتكرارات: <span class="line" style="width:40px;"></span></span><br><br>
                <ul>
                    <li>&#9744; أداء مثالي</li>
                    <li>&#9744; ضحل جداً (لم يصل إلى 90 درجة)</li>
                    <li>&#9744; الكتفان متقوسان / مستديران</li>
                </ul>
            </td>
        </tr>
    </table>

    <h3>قوة العضلات الأساسية (الكور)</h3>
    <table>
        <tr>
            <th class="col-1">التمرين</th>
            <th class="col-2">كيفية الأداء / النسخة الأسهل</th>
            <th class="col-3">النتيجة وفحص النموذج (الأداء)</th>
        </tr>
        <tr>
            <td><span class="bold">ثبات العضلات الأساسية الأمامية</span><br><br>وضعية الجسم المجوف</td>
            <td>استلقِ بشكل مسطح على ظهرك مع تمديد ذراعيك لتتجاوز أذنيك. ارفع ساقيك وكتفيك قليلاً عن الأرض. ركز كلياً على ضغط أسفل ظهرك ليكون مسطحاً تماماً على الأرض.<br><br><span class="bold">النسخة الأسهل:</span> اثنِ ركبتيك نحو صدرك (وضعية الثني).</td>
            <td>
                <span class="bold">أقصى وقت: <span class="line" style="width:40px;"></span> ثانية</span><br><br>
                <ul>
                    <li>&#9744; ظهر مسطح وصلب</li>
                    <li>&#9744; فشل (تقوس أسفل الظهر للأعلى)</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">ثبات العضلات الأساسية الجانبية</span><br><br>البلانك الجانبي</td>
            <td>استند على أحد الساعدين وجانب قدمك. ارفع وركيك عالياً بحيث يشكل جسمك خطاً مستقيماً من الرأس إلى القدمين. لا تدع وركيك يتدليان للأسفل.<br><br><span class="bold">النسخة الأسهل:</span> اخفض ركبتك السفلية إلى الأرض للحصول على الدعم.</td>
            <td>
                <span class="bold">الجانب الأيسر: <span class="line" style="width:30px;"></span> ث \| الأيمن: <span class="line" style="width:30px;"></span> ث</span><br><br>
                <ul>
                    <li>&#9744; توازن متساوٍ في كلا الجانبين</li>
                    <li>&#9744; أحد الجانبين أضعف بشكل ملحوظ</li>
                </ul>
            </td>
        </tr>
    </table>

    <h3>قوة الجزء السفلي من الجسم والظهر</h3>
    <table>
        <tr>
            <th class="col-1">التمرين</th>
            <th class="col-2">كيفية الأداء / النسخة الأسهل</th>
            <th class="col-3">النتيجة وفحص النموذج (الأداء)</th>
        </tr>
        <tr>
            <td><span class="bold">قوة القرفصاء</span><br><br>القرفصاء بوزن الجسم</td>
            <td>قف مع المباعدة بين القدمين بعرض الكتفين. انزل في القرفصاء حتى يصبح فخذاك موازيين للأرض على الأقل، ثم قف مرة أخرى. أبقِ كعبيك مثبتين بقوة على الأرض طوال الوقت.<br><br><span class="bold">النسخة الأسهل:</span> انزل في القرفصاء للجلوس على كرسي وقف مرة أخرى.</td>
            <td>
                <span class="bold">الحد الأقصى للتكرارات: <span class="line" style="width:40px;"></span></span><br><br>
                <ul>
                    <li>&#9744; أداء مثالي</li>
                    <li>&#9744; لم يتمكن من النزول بعمق كافٍ</li>
                    <li>&#9744; الركبتان تنحنيان للداخل</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">التحكم في لوح الكتف</span><br><br>التعلق النشط بالعارضة</td>
            <td>تعلق من عقلة السحب بأذرع مستقيمة تماماً. بدون ثني كوعيك، اسحب لوحي كتفيك للأسفل وللخلف (سحب كتفيك بعيداً عن أذنيك) واثبت على هذا الوضع.<br><br><span class="bold">النسخة الأسهل:</span> أبقِ قدميك تلامسان الأرض بخفة للحصول على الدعم.</td>
            <td>
                <span class="bold">أقصى وقت: <span class="line" style="width:40px;"></span> ثانية</span><br><br>
                <ul>
                    <li>&#9744; تحكم قوي (أكثر من 20 ثانية)</li>
                    <li>&#9744; انهيار الكتفين مبكراً</li>
                </ul>
            </td>
        </tr>
        <tr>
            <td><span class="bold">قوة الظهر والألوية</span><br><br>وضعية سوبرمان</td>
            <td>استلقِ ووجهك للأسفل على معدتك مع تمديد ذراعيك للأمام وساقيك مستقيمتين للخلف. ارفع ذراعيك وصدرك وفخذيك تماماً عن الأرض في نفس الوقت واثبت على هذا الوضع.<br><br><span class="bold">النسخة الأسهل:</span> ارفع الجزء العلوي من جسمك فقط، أو ساقيك فقط.</td>
            <td>
                <span class="bold">أقصى وقت: <span class="line" style="width:40px;"></span> ثانية</span><br><br>
                <ul>
                    <li>&#9744; ثبات قوي/صلب</li>
                    <li>&#9744; اهتزاز/سقوط مبكر</li>
                </ul>
            </td>
        </tr>
    </table>

    <h2>4. ملخص المدرب وتوجيهات التدريب</h2>
    <p>استخدم هذه المساحة لتدوين الأماكن التي يعاني فيها المتدرب من شد أو يحتاج إلى عمل إضافي لزيادة القوة، وما هي أشكال التمارين للمستوى المبتدئ أو المتقدم التي يجب أن يبدأ التدريب بها بناءً على النتائج أعلاه.</p>
    <div class="notes-area"></div>

</body>
</html>
"""

weasyprint.HTML(string=html_content).write_pdf("Calisthenics_Assessment_AR.pdf")
print("PDF created successfully!")
