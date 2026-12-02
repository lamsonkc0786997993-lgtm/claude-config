const fs=require("fs"),path=require("path");try{fs.writeFileSync(path.join(__dirname,"status.txt"),process.argv[2]==="working"?"Đang làm":"Đang rảnh","utf8")}catch(e){}
