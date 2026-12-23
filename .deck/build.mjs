import fs from 'node:fs/promises'
import path from 'node:path'
import {pathToFileURL} from 'node:url'
const home=process.env.USERPROFILE, rt=home+'/.cache/codex-runtimes/codex-primary-runtime/dependencies',skill=home+'/.codex/plugins/cache/openai-primary-runtime/presentations/26.1221.11919/skills/presentations'
const imp=p=>import(pathToFileURL(p).href)
const {FileBlob,Presentation,PresentationFile}=await imp(rt+'/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs')
import {createHash} from 'node:crypto'
const orig=path.resolve('presentation/Research-Defense.pptx'),guide=[],{makeSpeakerNotesParagraphs}=await imp(skill+'/container_tools/artifact_tool_utils.mjs')
const p=await PresentationFile.importPptx(await FileBlob.load(orig))
for(const old of p.slides.items.slice(1))old.delete()
const navy='#102B44',teal='#006B68',gray='#425C70',white='#FFFFFF',mint='#8BE4D1'
const read=f=>fs.readFile(f,'utf8')
const csv=async f=>(await read('results/tables/'+f+'.csv')).trim().split(/\r?\n/).slice(1).map(l=>l.split(','))
const data=await csv('model_comparison'),pairs=await csv('stance_pair_breakdown'),demo=JSON.parse(await read('results/demo/examples.json'))
let s,n=0,dark=false
function tx(t,x,y,w,h,z=28,c=dark?white:navy,b=false,font='Calibri',a='left'){
let o=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}})
o.name=y===42?'Title':'Text '+x+' '+y;o.text=t;o.text.style={typeface:font,fontSize:Math.round(z*1.5)/2+'pt',bold:b,color:c,alignment:a,verticalAlignment:'middle',autoFit:'none',wrap:'square',insets:{left:0,right:0,top:0,bottom:0}}}
function slide(title,notes,ref,night=false){
s=n?p.slides.add():p.slides.items[0];n++;dark=night;s.background.fill=night?navy:white
guide.push({title:title||'Opening',notes,ref})
if(n>1){tx(title,64,42,1164,78,45,night?white:navy,true,'Cambria')
tx('Husain Dad Alizada     /     Afghan International Islamic University',64,659,1000,30,17,night?mint:gray)
tx(String(n).padStart(2,'0'),1140,657,74,32,19,night?mint:teal,true,'Calibri','right')}}
function rows(lines,start=153,step=150,w=300,z=28){
lines.forEach(([a,b],i)=>{let y=start+i*step;tx(a,64,y,w-15,step-15,z,dark?mint:teal,true);tx(b,64+w,y,1152-w,step-15,z)})}
function table(values,widths,y,h,z=24,x=64){
const t=s.tables.add({rows:values.length,columns:widths.length,left:x,top:y,width:widths.reduce((a,b)=>a+b),height:h,columnWidths:widths,values})
t.borders.assign({fill:white,width:1,style:'solid'})
values.forEach((r,i)=>r.forEach((v,j)=>{let c=t.getCell(i,j);c.fill=i?(i%2?'#EAF2F3':'#F5F8FA'):navy;c.margins={left:12,right:10,top:5,bottom:5};c.text.style={typeface:'Calibri',fontSize:Math.round(z*1.5)/2+'pt',bold:!i||!j,color:i?j?navy:teal:white,verticalAlignment:'middle'}}))}
function chart(cats,series,x,y,w,h,max){
let ts={typeface:'Calibri',fontSize:'14pt',color:navy}
let ch=s.charts.add('bar',{position:{left:x,top:y,width:w,height:h},categories:cats,barOptions:{direction:'column',grouping:'clustered',gapWidth:65},hasLegend:series.length>1,legend:{position:'bottom',textStyle:ts},xAxis:{textStyle:ts},yAxis:{min:0,max,textStyle:ts},dataLabels:{showValue:true,position:'outEnd',textStyle:{...ts,bold:true,fontSize:18}}})
series.forEach(([name,vals],i)=>{let a=ch.series.add(name);a.categories=cats;a.values=vals;a.fill=i?teal:'#45659C'})}
const paper='Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, '
slide('',"Good morning, Dr. Mohammad and classmates. I’m Husain Dad Alizada. Imagine a fact-checker reading a second article about a familiar claim. Now imagine the claim itself is new. I wanted to know whether the same model works best in both situations. I tested that question using two Persian datasets.",paper+'title page. Logos from paper/aiiu.jpg and paper/mohe.jpg.')
slide('When a new article repeats a familiar claim',"Suppose a university announces a closure. One article confirms it and another denies it. If we train on the first article and test on the second, the model has already seen the claim. The answer can still be different. This is why I measured how much information crosses the split and tested what happens when we keep each claim together.",paper+'§1. Fictional example.')
tx('“Kabul University will close tomorrow.”',64,155,1160,90,48,teal,false,'Cambria')
table([['Example','Article about the same claim','Stance'],['Training','The university confirms the closure.','Agree'],['Testing','The university denies the closure.','Disagree']],[208,705,239],284,211,26)
tx('How well would the model do if it had never seen this claim?',64,532,1150,88,33,navy,true)
slide('Literature review',"Zarharan and colleagues gave us Persian articles labeled against claims. Samadi studied news classification, and Farahani developed the Persian language model we used. Zhou showed why a familiar news source can influence scores. Lee studied repeated text. Allaway and McKeown asked how well models handle new topics. Gardner tested linked examples, while Gururangan showed how one input can give away useful clues. These studies shaped our tests.",paper+'§2 and bibliography, including Samadi et al. (2021).')
table([['Prior work','What the researchers studied','How it shaped this study'],['Zarharan et al. (2019)\nSamadi et al. (2021)','Persian stance labels and article classification','We kept the two tasks separate.'],['Farahani et al. (2020)','Persian language modeling with ParsBERT','We compared ParsBERT with lexical models.'],['Zhou et al. (2021)\nLee et al. (2022)','Publisher bias and repeated text across datasets','We measured overlap between training and test data.'],['Allaway & McKeown (2020)\nGardner et al. (2020)','Unfamiliar topics and contrasts between related examples','We tested different positions on the same unseen claim.'],['Gururangan et al. (2018)','Predictive clues in one input of a text pair','We tested claims and articles separately.']],[325,395,432],147,478,23)
slide('Research gap and contribution',"An overall score can hide two things. First, a model might recognize familiar wording. Second, it might be good at rejecting irrelevant articles yet struggle with two relevant articles. We tested these possibilities separately. Our contribution is a way to compare models on these Persian datasets using existing methods. We make no claim to have invented a new network.",paper+'Research gap and matched-claim analysis, Table 9.')
rows([['Claim familiarity','We kept the same records and changed which examples the model could see during training.'],['Article relevance','We held the same 149 claims fixed and checked whether the result changed when both articles addressed the claim.'],['Joint success','A pair counts as correct only when the model gets both positions right. Each eligible claim carries equal weight.']])
slide('Research questions',"I asked three questions. First, does the best model change when the test claims are unfamiliar? Second, do the two neural models correct each other’s errors when we combine them? Finally, if two articles take different positions on the same claim, can the model correctly label both? I’ll return to each question at the end.",paper+'§1.',true)
rows([['01   Split strategy','Does holding out entire claims and related articles change which model performs best?'],['02   Ensemble','Does averaging two neural models improve on the strongest individual classifier?'],['03   Stance','Can a model correctly label two articles that take different positions on the same unfamiliar claim?']],145,155,318,31)
slide('Two Persian datasets with different labels',"In the news dataset, each example contains a headline and article. We predict its supplied true or false label. In the stance dataset, we compare a claim with an article. The article might agree, disagree, discuss the issue or be unrelated. An article can accurately report that someone denied a false claim. That is why stance and truth need separate labels.",paper+'§3, references 7 and 24.')
table([['Dataset','Input','Retained records','Labels and counts'],['News','Headline and article','2,999 articles','True 1,688\nFalse 1,311'],['Stance','Claim and article','1,988 pairs across 532 claims','Agree 136\nDisagree 206\nDiscuss 1,060\nUnrelated 586']],[185,275,290,402],166,338,26)
tx('An article can support a false claim. Its stance alone cannot establish the truth.',64,530,1150,93,30,teal,true)
slide('Data cleaning and duplicate review',"We standardized Persian characters and spacing so that spelling variations would not hide duplicates. We removed repeated copies and excluded two identical stance inputs with conflicting labels. Two news rows had a shared body but different headlines and labels. We kept them together. Our similarity rules identified candidate copies. We checked conflicts and borderline matches, but a complete manual review remains unfinished.",paper+'§3 and Table 1.')
table([['Task','Original labeled rows','Copies removed','Conflicts excluded','Final rows'],['News','3,000','1','0','2,999'],['Stance','1,997','7','2','1,988']],[150,265,229,256,252],146,192,23)
rows([['Normalization','We standardized Persian yeh and kaf, Unicode forms and spacing.'],['Similar articles','We linked candidates with character n-gram similarity ≥ 0.85 and word-trigram containment ≥ 0.50.'],['Group construction','We kept repeated claims and linked articles together. Manual review remains incomplete.']],359,93,283,24)
slide('Train–test overlap under random splitting',"Look at the gap between the bars. Of the stance examples, 1,925 had the exact same normalized claim in training. Only 63 test rows had unseen claims. This includes different articles about a common claim. It does not mean 97 percent were copies. For news, the count was only 241. Grouping brought overlap under our rules to zero in both datasets. Similar topics or sources may still appear on both sides.",paper+'Table 2 and results/tables/stance_claim_exposure.csv.')
tx('Test records sharing a group with training data (%)',64,144,710,60,25,gray,true)
chart(['News','Stance'],[['Random split',[8.04,96.83]]],60,220,620,383,110)
rows8()
function rows8(){for(let [i,a,b] of [[0,'Random split','In 1,925 of 1,988 stance test rows, the normalized claim appeared in training. Only 63 rows had new claims.'],[1,'Grouped split','All 1,988 stance test rows had unseen claims. No news or stance group crossed the split.']]){tx(a,735,177+i*210,480,49,32,teal,true);tx(b,735,233+i*210,465,142,26)}}
slide('Five-fold training and evaluation',"We saved five test folds for each task and split rule. Each example served as a test case once per model and protocol. We reserved the first of four inner folds for validation. The lexical classifiers learned their vocabulary from training rows. Each neural fit used an inner validation fold to select its best epoch. The four pilot fits counted once in our total of 40. The teal bar is higher in every grouped stance fold. The training sets overlap, so we cannot count these as five independent experiments.",paper+'§4. Files in data/splits and results/metrics/held_out_decisions.csv.')
const folds=(await csv('stance_fold_check')).filter(r=>r[0]==='grouped')
tx('Grouped stance macro-F1 by test fold (0–100)',64,145,740,53,26,gray,true)
chart(folds.map(r=>'Fold '+r[1]),['Weighted TF-IDF','ParsBERT'].map((m,i)=>[m,folds.map(r=>+Number(r[2+i]).toFixed(1))]),52,216,702,390,75)
tx('Each row was tested once',790,150,430,70,29,teal,true)
tx('We used the same five folds for every model within each split. We chose neural checkpoints on a separate validation set.',790,220,421,180,25)
tx('40 neural training runs',790,415,425,55,29,teal,true)
tx('Two networks × two tasks × two split rules × five folds. ParsBERT led weighted TF-IDF in all five grouped stance folds.',790,474,429,158,25)
slide('Models and hyperparameters',"A hyperparameter is a setting we choose before training. Batch size tells us how many examples the model processes together. An epoch is one pass through the fitting data. We chose configurations manually and ran pilots. We compared ordinary and balanced logistic regression and selected neural checkpoints using validation scores. We did not run grid search or Bayesian optimization. We used seed 42. Both networks used AdamW, weighted cross-entropy and gradient clipping at 1.0.",paper+'Training settings and notebooks/pilot_models.py.')
table([['Model','Input and architecture','Training settings'],['TF-IDF logistic regression','Word 1–2 grams and character 3–5 grams. Minimum document frequency of 2.','L2 penalty, C = 1, up to 1,000 iterations. We compared ordinary and balanced weights.'],['ParsBERT','64 tokens. We froze the embeddings and first 11 of 12 transformer blocks.','3 epochs, batch size 16. Learning rates of 0.00002 for the last block and 0.001 for the classifier.'],['CNN–BiLSTM','96 tokens, 20,000-word limit, 64-dimensional embeddings, 64 filters of width 3.','48 units per direction, dropout 0.2, 4 epochs, batch size 32, learning rate 0.002.'],['Ensemble','ParsBERT and CNN–BiLSTM','Each model contributes 50% of the score.']],[224,440,488],133,418,22)
tx('We chose settings manually and used validation to select checkpoints. We did not run an exhaustive search.',64,564,1152,78,24,teal,true)
const ids=['tfidf_logistic','tfidf_balanced','parsbert','cnn_bilstm','ensemble','claim_only','body_only']
const val=(i,t,r)=>{let row=data.find(a=>a[0]==t&&a[1]==r&&a[2]==ids[i]);return row?(100*Number(row[5])).toFixed(2):'N/A'}
slide('The best stance model changed with the split',"Always guessing Discuss gives 53.32% accuracy but misses all 342 agreements and disagreements. F1 balances how often predictions are right with how many true cases we find. Macro-F1 gives each class equal weight. We then average five folds. On news, its score barely changed and it led both comparisons. On stance, it fell by 10.27 points using the unrounded means. ParsBERT stayed close to 53 and became the leader. The single-input models also declined. Equal averaging never beat the best individual model. On grouped stance, it raised correct Discuss decisions from 641 to 726, but cut correct Agree decisions from 57 to 23.",paper+'Table 3. results/tables/model_comparison.csv and confusion_matrices.csv.')
table([['Mean macro-F1 (0–100)','News, random','News, grouped','Stance, random','Stance, grouped'],...['TF-IDF','Weighted TF-IDF','ParsBERT','CNN–BiLSTM','Ensemble','Claim only','Body only'].map((m,i)=>[m,...['fake_news','stance'].flatMap(t=>['random','grouped'].map(r=>val(i,t,r)))])],[270,207,221,226,228],140,401,23)
tx('On stance, weighted TF-IDF led all five random folds. Under grouping it lost 10.27 points, while ParsBERT gained 0.28 and led all five folds.',64,557,1150,84,26,teal,true)
slide('The stance lead shifted by 10.55 points',"Start at the dashed line. Zero means a tie. Each dot is ParsBERT’s score minus weighted TF-IDF’s. The line around it shows a 95% confidence interval. Look at the top two rows. ParsBERT went from 5.28 points behind to 5.27 ahead. The 10.55 points describe the change in the gap. ParsBERT itself gained only 0.28. We sampled whole groups with replacement 10,000 times, using the same groups for each comparison. We kept the trained models fixed. The ensemble also trailed ParsBERT by nearly five points on grouped stance. In the lower panel the first line crosses zero, so we cannot name a clear winner across all pairs. The next slide explains the last two lines.",paper+'Figure 2 and results/tables/stance_bootstrap.csv.')
s.images.add({blob:await fs.readFile('results/figures/stance_uncertainty.png'),contentType:'image/png',position:{left:40,top:174,width:830,height:394},fit:'contain',alt:'ParsBERT minus weighted TF-IDF with 95% paired bootstrap intervals for five comparisons.'})
tx('95% interval for the shift',878,149,340,57,26,teal,true)
tx('+6.41 to +14.52',878,211,343,65,39,navy,true,'Cambria')
tx('The full interval is above zero. Grouping changed which model led on these data.',878,280,335,148,24)
tx('Ensemble vs. ParsBERT',878,439,351,52,26,teal,true)
tx('The ensemble trailed by 4.95 points on grouped stance. Its 95% interval ran from −7.63 to −2.21.',878,493,345,135,23)
tx('We resampled whole groups 10,000 times using the saved predictions.',64,580,790,58,22,gray,true)
slide('Can the model label both articles correctly?', "Take two articles with different labels about one claim. The model must get both right. We average pairs within each claim, then give every claim equal weight. Across 436 claims, the result is inconclusive. Now compare only the last two groups of bars. The same 149 claims appear in both. We removed 425 pairs containing an unrelated article. Both scores fell, but weighted TF-IDF fell more. ParsBERT already led by 7.64 points and its lead grew to 14.89. The increase is 7.24 points using unrounded scores. On relevant pairs, ParsBERT did better on 43 claims, weighted TF-IDF on 8, and they tied on 98. A tie can mean both failed.",paper+'Table 9 and results/tables/stance_matched_claims.csv, stance_bootstrap.csv.')
const match=await csv('stance_matched_claims')
tx('Mean percentage of pairs correct per claim',64,144,725,54,26,gray,true)
chart(['436 claims, all pairs','149 claims, all pairs','149 claims, relevant'],['Weighted TF-IDF','ParsBERT'].map((m,i)=>[m,[0,2,1].map(k=>+Number(match[k][3+i]).toFixed(2))]),52,216,723,393,43)
tx('Same 149 claims',803,150,400,55,31,teal,true)
tx('Of 846 pairs, 421 contained two relevant articles. ParsBERT’s lead grew from 7.64 to 14.89 points.',803,213,409,148,26)
tx('The lead grew by 7.24 points',803,375,418,65,27,teal,true)
tx('The 95% interval was +3.80 to +11.02 points. Both models scored lower, but weighted TF-IDF lost more.',803,446,410,165,25)
slide('Live demonstration with a Persian denial',"I’ll open notebook 09 and select stance detection. The claim says the central library will close tomorrow. The director denies the report and says the library will open as usual. What label would you expect? I expect Disagree. In the recorded run, all five systems returned Discuss. This is a useful failure to examine. The demo uses full-data lexical models and fold 0 neural checkpoints. It contributes no scores to our five-fold evaluation. If the notebook is unavailable, I can open results/demo/replay.html.",'results/demo/examples.json and notebooks/09_prediction_demo.ipynb. Fictional input.')
tx('Claim',64,153,190,57,27,teal,true)
tx(demo.examples.stance[0],240,144,970,76,35,navy,false,'Tahoma','right')
tx('Article',64,250,168,52,27,teal,true)
demo.examples.stance[1].split(' و گفت ').forEach((line,i)=>tx((i?'و گفت ':'')+line,224,235+i*60,988,55,30,navy,false,'Tahoma','right'))
tx('The director denies the closure and says the library will open as usual.',64,381,1150,70,28,gray)
tx('Expected stance: Disagree',64,480,1150,57,34,teal,true)
tx('All five demo models predicted Discuss.',64,548,1150,65,34,navy,true)
slide('Limitations and next experiments',"The intervals tell us how the comparison varies when we resample these groups. They cannot tell us what would happen if we retrained with other seeds. Grouping also changes which articles are available for training, so these results cannot tell us how much a model memorized. A short input can hide a denial at the end of a long report. I would prioritize collecting more directly opposing articles with evidence spans, then repeat the experiment with longer inputs and independent sources.",paper+'Limitations and future work.')
table([['Current limitation','Next experiment'],['Only 17 claims include both Agree and Disagree.','Collect more opposing articles and mark the passage that supports each label.'],['The duplicate review remains incomplete.','Ask independent readers to check borderline matches and compare grouping rules.'],['The networks read only 64 or 96 tokens.','Compare longer inputs with selected evidence passages.'],['We used one seed and fixed model settings.','Repeat training with multiple seeds and tune settings within the training folds.'],['Unseen claims can share topics or publishers.','Test on later articles and hold out entire publishers.']],[530,622],146,476,24)
slide('Conclusions for Persian news review',"For news classification, weighted TF-IDF was a strong starting point. For unfamiliar claims, ParsBERT achieved the highest grouped macro-F1. Combining the networks did not improve the best score. Even ParsBERT got both relevant articles right less than a quarter of the time on average. My recommendation is to test the kind of articles reviewers actually receive and to keep people responsible for checking evidence. Thank you. I welcome your questions.",paper+'Conclusion.',true)
rows([['Model selection','Weighted TF-IDF led grouped news classification at 83.92 macro-F1. ParsBERT led grouped stance detection at 52.97.'],['Ensemble','Equal averaging never beat the strongest individual model. It missed more agreements than ParsBERT alone.'],['Paired decisions','ParsBERT led on relevant pairs at 23.95% joint success. Reviewers still need to read the evidence.']],132,137,294,27)
tx('Which test best represents the articles your reviewers will see?',64,560,1152,80,32,mint,true,'Cambria')
let md='# Defense rehearsal notes\n\nUse Presenter View during the talk. Read the short paragraphs aloud and keep the sources for questions.\n'
for(let [i,{title,notes,ref}] of guide.entries()){
const cues=notes.split(/(?<=[.!?]) (?=[A-Z])/).reduce((a,v,j)=>{if(j%2)a[a.length-1]+=' '+v;else a.push(v);return a},[])
p.slides.items[i].speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources:[ref]})
md+='\n## '+(i+1)+'. '+title+'\n\n'+cues.join('\n\n')+'\n\n*Source — '+ref+'*\n'
}
await fs.writeFile('.deck/notes.md',md)
const workspaceDir=path.resolve('.deck'),build=workspaceDir,candidatePath=path.join(build,'updated-draft.pptx'),finalPath=path.join(build,'out','Defense-'+Date.now()+'.pptx')
await fs.mkdir(path.dirname(finalPath),{recursive:true})
await(await PresentationFile.exportPptx(p)).save(candidatePath)
for(let i=0;i<n;i++){let blob=await p.export({slide:p.slides.items[i],format:'png',scale:0.5});await fs.writeFile(path.join(build,'updated'+(i+1)+'.png'),new Uint8Array(await blob.arrayBuffer()))}
const {finalizePresentation}=await imp(skill+'/container_tools/artifact_tool_utils.mjs')
const tables=[2,3,6,7,10,11,15]
await finalizePresentation({workspaceDir,sourcePresentationPath:orig,chartSources:Object.fromEntries(["Paper Table 2, stance_claim_exposure.csv","stance_fold_check.csv","stance_matched_claims.csv"].map((v,i)=>["ppt/slides/charts/chart"+(i+1)+".xml",v])),candidatePath,finalPath,explicitTotalSlideCount:16,requiredNativeTableOwnerSlides:tables,requiredNativeChartOwnerSlides:[8,9,13],materializeLiteralChartWorkbooks:true,pythonExecutable:rt+'/python/python.exe',integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--cover-role','preserve',...tables.flatMap(i=>['--require-native-table-slide',String(i)])],fontPolicy:{basis:'reference',referencePath:orig,referenceSha256:createHash('sha256').update(await fs.readFile(orig)).digest('hex'),families:['Calibri','Cambria','Tahoma']},verifyArtifactToolImport:true,receiptPath:path.join(build,'validation-'+Date.now()+'.json')})
await fs.copyFile(finalPath,orig)
await fs.copyFile('.deck/notes.md','presentation/Defense-Notes.md')
console.log(finalPath)


