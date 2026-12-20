function Table(t)
  local n=#t.colspecs
  local lengths={}
  for i=1,n do lengths[i]=0 end
  local function visit(rows)
    for _,row in ipairs(rows) do
      for i,cell in ipairs(row.cells) do
        local x=pandoc.utils.stringify(cell.contents)
        lengths[i]=math.max(lengths[i] or 0, utf8.len(x) or #x)
      end
    end
  end
  visit(t.head.rows)
  for _,body in ipairs(t.bodies) do visit(body.body) end
  local weights={};local sum=0
  for i=1,n do weights[i]=math.max(12,math.min(60,lengths[i])^0.82);sum=sum+weights[i] end
  for i=1,n do t.colspecs[i]={t.colspecs[i][1],weights[i]/sum} end
  return {pandoc.RawBlock('latex','\\begingroup\\small\\setlength{\\tabcolsep}{3pt}'),t,pandoc.RawBlock('latex','\\endgroup')}
end
