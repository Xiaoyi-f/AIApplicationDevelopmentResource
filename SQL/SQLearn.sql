-- 从 students 表格中回传全部栏位的资料
SELECT * FROM students;
-- 从 students 表格中选取姓名、班级、成绩三个栏位
SELECT 姓名, 班级, 成绩 FROM students;
-- 每次显示 5 笔资料，跳过前面 10 笔
SELECT 姓名, 班级, 成绩
FROM Students
LIMIT 5
OFFSET 10;
-- 显示 1 年 2 班的资料
SELECT 姓名, 班级, 成绩
FROM Students
WHERE 班级 = '1 年 2 班';
-- 显示 1 年 2 班以外的资料
SELECT 姓名, 班级, 成绩
FROM Students
WHERE 班级 <> '1 年 2 班';
-- 使用班级名称来进行排序
SELECT 姓名, 班级, 成绩
FROM Students
WHERE 班级 <> '1 年 2 班'
ORDER BY 班级;
-- 使用班级名称和成绩来进行排序
SELECT 姓名, 班级, 成绩
FROM Students
WHERE 班级 <> '1 年 2 班'
ORDER BY 班级, 成绩;
-- 使用班级名称和成绩来进行排序 (成绩由高排到低)
SELECT 姓名, 班级, 成绩
FROM Students
WHERE 班级 <> '1 年 2 班'
ORDER BY 班级, 成绩 DESC;
-- 查询张小婷同学
SELECT 姓名, 班级, 成绩
FROM students
WHERE 姓名 = '张小婷';
-- 查询所有姓「张」的同学
SELECT 姓名, 班级, 成绩
FROM students
WHERE 姓名 LIKE '张%';
-- 查询所有姓「张」，名字只有两个字的同学
SELECT 姓名, 班级, 成绩
FROM students
WHERE 姓名 LIKE '张_';
-- 查询成绩大于且等于 80 分
SELECT 姓名, 班级, 成绩
FROM students
WHERE 成绩 >= 80;
-- 查询成绩介于 80 和 90 分
SELECT 姓名, 班级, 成绩
FROM students
WHERE 成绩 >= 80 AND 成绩 <90;
-- 使用 BETWEEN 关键字来查询分数区间
SELECT 姓名, 班级, 成绩
FROM students
WHERE 成绩 BETWEEN 80 AND 90;
-- 查询出成绩在 80 到 90 之间，且班级是「1 年 1 班」或「1 年 2 班」的学生
SELECT 姓名, 班级, 成绩
FROM students
WHERE 成绩 BETWEEN 80 AND 90 AND (班级 = '1 年 1 班' OR 班级 = '1 年 2 班');
-- 使用 IN 关键字来简化多个 OR 条件的使用
SELECT 姓名, 班级, 成绩
FROM students
WHERE 成绩 BETWEEN 80 AND 90 AND (班级 IN ('1 年 1 班', '1 年 2 班'));
-- 计算成绩栏的平均值、加总值、最大值、最小值、计数
SELECT AVG(成绩), SUM(成绩), MAX(成绩), MIN(成绩), COUNT(成绩)
FROM students;
-- 使用 AS 关键字设定别名
SELECT AVG(成绩) AS 成绩平均, MAX(成绩) AS 最高分
FROM students;
-- 四舍五入到小数第一位
SELECT ROUND(AVG(成绩),1) AS 成绩平均
FROM students;
-- 四舍五入到整数位
SELECT ROUND(AVG(成绩)) AS 成绩平均
FROM students;
-- 查询各班的成绩平均，并将分数由高至低排序
SELECT 班级, ROUND(AVG(成绩)) AS 成绩平均
From students
GROUP BY 班级
ORDER BY 成绩平均 DESC;
-- 查询成绩平均大于且等于 80 的班级，并将分数由高至低排序
SELECT 班级, ROUND(AVG(成绩)) AS 成绩平均
From students
GROUP BY 班级
HAVING 成绩平均 >= 80
ORDER BY 成绩平均 DESC;
-- 计算整个表格的行数
SELECT COUNT(*)
FROM students;
-- 计算「社团」栏的行数 (会忽略空白值)
SELECT COUNT(社团)
FROM students;
-- 计算有多少种社团
SELECT COUNT(DISTINCT 社团)
FROM students;
-- 列出社团的编号名称
SELECT DISTINCT 社团
FROM students;
-- 列出社团的编号名称 (不包含空值)
SELECT DISTINCT 社团
FROM students
WHERE 社团 IS NOT NULL
ORDER BY 社团;
-- 建立名为 clubs 的表格，包含社团编号 (主键) 和社团名称两个栏位
CREATE TABLE clubs (
社团编号 INT PRIMARY KEY,
社团名称 VARCHAR(15)
);
-- 删除名为 clubs2 的表格
DROP TABLE clubs2;
-- 插入资料到社团表格
INSERT INTO clubs (社团编号, 社团名称)
VALUES (101, '吉他社'), (102, '篮球社'), (103, '美术社'), (104, NULL);
SELECT * FROM clubs;
-- 更新资料
UPDATE clubs
SET 社团名称 = '舞蹈社'
WHERE 社团编号 = 104;
-- 删除资料
DELETE
FROM clubs
WHERE 社团编号 = 104;
-- 查询学生报名的社团名称 (LEFT JOIN - 照左比对拼接)
Select students.姓名, students.社团, clubs.社团名称
From Students
LEFT JOIN clubs
On students.社团 = clubs.社团编号
WHERE 班级 = '1 年 1 班';
-- 查询学生报名的社团名称 (INNER JOIN - 左右交集拼接)
Select students.姓名, students.社团, clubs.社团名称
From Students
INNER JOIN clubs
On students.社团 = clubs.社团编号
WHERE 班级 = '1 年 1 班';
