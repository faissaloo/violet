// SPDX-License-Identifier: GPL-3.0-or-later
#include <QPainter>
#include <QProxyStyle>
#include <QStyleFactory>
#include <QStyleOption>
#include <QStylePlugin>
#include <QWidget>

// Keep native hit testing, accelerators, platform hints and text layout.
class Violet final : public QProxyStyle {
    static QColor edge(const QStyleOption *o) {
        if (!(o->state & State_Enabled)) return {};
        if (o->state & State_HasFocus) return QColor(0xa378ff);
        if (o->state & State_MouseOver) return QColor(0xc3a2ff);
        return {};
    }

    static void outline(QPainter *p, QRect r, QColor c) {
        p->setPen(c);
        p->setBrush(Qt::NoBrush);
        p->drawRect(r.adjusted(0,0,-1,-1));
    }

    static void bevel(QPainter *p, QRect r, QBrush face, bool down, QColor ring = {}) {
        if (r.isEmpty()) return;
        p->fillRect(r, face);
        for (int i=0; i<2 && r.width()>2 && r.height()>2; ++i) {
            QColor light(i ? 0x696a77 : 0xa2a3af), dark(i ? 0x272831 : 0x0c0c13);
            if (down) qSwap(light, dark);
            p->fillRect(r.x(),r.y(),r.width(),1,light);
            p->fillRect(r.x(),r.y(),1,r.height(),light);
            p->fillRect(r.x(),r.bottom(),r.width(),1,dark);
            p->fillRect(r.right(),r.y(),1,r.height(),dark);
            r.adjust(1,1,-1,-1);
        }
        if (ring.isValid()) {
            outline(p,r.adjusted(-2,-2,2,2),ring);
            outline(p,r.adjusted(-1,-1,1,1),QColor(0x17171e));
        }
    }
public:
    Violet() : QProxyStyle(QStyleFactory::create("Windows")) {}

    QPalette standardPalette() const override {
        QPalette pal = QProxyStyle::standardPalette();
        pal.setColor(QPalette::Window, QColor(0x42434c));
        pal.setColor(QPalette::Base, QColor(0x202127));
        pal.setColor(QPalette::AlternateBase, QColor(0x292a33));
        pal.setColor(QPalette::Button, QColor(0x676873));
        pal.setColor(QPalette::Highlight, QColor(0x7532db));
        pal.setColor(QPalette::ToolTipBase, QColor(0x1b1b21));
        pal.setColor(QPalette::Light, QColor(0xa2a3af));
        pal.setColor(QPalette::Midlight, QColor(0x696a77));
        pal.setColor(QPalette::Mid, QColor(0x32333c));
        pal.setColor(QPalette::Dark, QColor(0x272831));
        pal.setColor(QPalette::Shadow, QColor(0x0c0c13));
        pal.setColor(QPalette::Link, QColor(0xd4baff));
        pal.setColor(QPalette::LinkVisited, QColor(0xefafef));
        for (auto role : {QPalette::WindowText,QPalette::ButtonText,QPalette::Text,
                          QPalette::ToolTipText,QPalette::HighlightedText,QPalette::BrightText}) {
            pal.setColor(role, QColor(role==QPalette::Text || role==QPalette::WindowText ? 0xf5f4fa : 0xffffff));
            pal.setColor(QPalette::Disabled,role,QColor(0xbdbfcb));
        }
        pal.setColor(QPalette::Disabled,QPalette::Button,QColor(0x50515b));
        pal.setColor(QPalette::PlaceholderText,QColor(0xbdbfcb));
        return pal;
    }
    void polish(QPalette &pal) override {
        QProxyStyle::polish(pal);
        if (pal.window().color().lightness()>150) pal=standardPalette();
    }
    void polish(QWidget *w) override {
        QProxyStyle::polish(w);
        if (w->inherits("QAbstractButton") || w->inherits("QComboBox") ||
            w->inherits("QAbstractSlider") || w->inherits("QTabBar"))
            w->setAttribute(Qt::WA_Hover);
    }
    int pixelMetric(PixelMetric m,const QStyleOption *o,const QWidget *w) const override {
        switch (m) {
        case PM_ButtonMargin: return 8;
        case PM_IndicatorWidth: case PM_IndicatorHeight:
        case PM_ExclusiveIndicatorWidth: case PM_ExclusiveIndicatorHeight: return 16;
        case PM_ScrollBarExtent: return 17;
        case PM_ScrollBarSliderMin: return 24;
        case PM_DefaultFrameWidth: return 2;
        case PM_TabBarTabHSpace: return 20;
        case PM_TabBarTabVSpace: return 10;
        default: return QProxyStyle::pixelMetric(m,o,w);
        }
    }
    void drawPrimitive(PrimitiveElement e,const QStyleOption *o,QPainter *p,const QWidget *w) const override {
        const auto &pal=o->palette;
        const QRect r=o->rect;
        const bool down=o->state & (State_Sunken|State_On);
        p->save();
        switch(e) {
        case PE_PanelButtonCommand: case PE_PanelButtonTool: case PE_PanelButtonBevel:
            if (!(o->state & State_AutoRaise) || down || edge(o).isValid())
                bevel(p,r,(o->state & State_On) ? pal.highlight() : pal.button(),down,edge(o));
            break;
        case PE_PanelLineEdit: case PE_FrameLineEdit: {
            const auto f=qstyleoption_cast<const QStyleOptionFrame *>(o);
            if (f && !f->lineWidth) {
                if (e==PE_PanelLineEdit) p->fillRect(r,pal.base());
            } else bevel(p,r,e==PE_PanelLineEdit ? QBrush(QColor(0x1b1b21)) : QBrush(Qt::NoBrush),true,edge(o));
            break;
        }
        case PE_FrameFocusRect: outline(p,r,QColor(0xa378ff)); break;
        case PE_FrameMenu: case PE_PanelMenu: case PE_FrameTabWidget:
            bevel(p,r,pal.window(),false); break;
        case PE_IndicatorCheckBox: case PE_IndicatorItemViewItemCheck: {
            const bool checked=o->state & (State_On|State_NoChange);
            bevel(p,r,checked?pal.highlight():pal.base(),true,edge(o));
            p->setPen(QPen(checked?pal.highlightedText().color():pal.text().color(),2));
            if(o->state & State_NoChange) p->drawLine(r.left()+4,r.center().y(),r.right()-4,r.center().y());
            else if(checked) {
                const QPoint mid(r.left()+r.width()*2/5,r.bottom()-4);
                p->drawLine(QPoint(r.left()+3,r.center().y()),mid);
                p->drawLine(mid,QPoint(r.right()-3,r.top()+4));
            }
            break;
        }
        case PE_IndicatorRadioButton: {
            p->setRenderHint(QPainter::Antialiasing);
            p->setBrush(pal.base());
            p->setPen(QPen(edge(o).isValid()?edge(o):QColor(0xa2a3af),1.5));
            p->drawEllipse(r.adjusted(1,1,-1,-1));
            if(o->state & State_On) {
                p->setBrush(pal.highlight());p->setPen(pal.highlightedText().color());
                p->drawEllipse(r.adjusted(4,4,-4,-4));
            }
            break;
        }
        default: p->restore(); QProxyStyle::drawPrimitive(e,o,p,w); return;
        }
        p->restore();
    }
    void drawControl(ControlElement e,const QStyleOption *o,QPainter *p,const QWidget *w) const override {
        const auto &pal=o->palette;
        const auto r=o->rect;
        p->save();
        switch(e) {
        case CE_HeaderSection: case CE_ScrollBarSlider:
            bevel(p,r,pal.button(),o->state & State_Sunken,edge(o)); break;
        case CE_ScrollBarAddPage: case CE_ScrollBarSubPage: p->fillRect(r,pal.base()); break;
        case CE_ProgressBarGroove: bevel(p,r,pal.base(),true); break;
        case CE_TabBarTabShape: {
            bool selected=o->state & State_Selected;
            bevel(p,r,selected?pal.window():pal.mid(),false,edge(o));
            if (selected) p->fillRect(r.x()+2,r.y()+2,r.width()-4,2,QColor(0xa378ff));
            break;
        }
        default: p->restore(); QProxyStyle::drawControl(e,o,p,w); return;
        }
        p->restore();
    }
    void drawComplexControl(ComplexControl c,const QStyleOptionComplex *o,QPainter *p,const QWidget *w) const override {
        if(c==CC_ComboBox) {
            p->save();
            const auto box=qstyleoption_cast<const QStyleOptionComboBox *>(o);
            const bool editable=box && box->editable;
            if(o->subControls & SC_ComboBoxFrame)
                bevel(p,o->rect,editable?o->palette.base():o->palette.button(),editable || (o->state & State_On),edge(o));
            if(o->subControls & SC_ComboBoxArrow) {
                QStyleOption arrow=*o;
                arrow.rect=subControlRect(c,o,SC_ComboBoxArrow,w);
                if(editable) bevel(p,arrow.rect,o->palette.button(),o->state & State_Sunken);
                arrow.rect=arrow.rect.adjusted(3,3,-3,-3);
                drawPrimitive(PE_IndicatorArrowDown,&arrow,p,w);
            }
            p->restore();return;
        }
        if(c==CC_Slider) {
            p->save();
            auto groove=subControlRect(c,o,SC_SliderGroove,w);
            const auto center=groove.center();
            if(o->state & State_Horizontal) groove.setHeight(6); else groove.setWidth(6);
            groove.moveCenter(center);
            if(o->subControls & SC_SliderGroove) bevel(p,groove,o->palette.base(),true);
            if(o->subControls & SC_SliderHandle) bevel(p,subControlRect(c,o,SC_SliderHandle,w),o->palette.button(),o->state & State_Sunken,edge(o));
            if (auto slider=qstyleoption_cast<const QStyleOptionSlider *>(o); slider && (o->subControls & SC_SliderTickmarks)) {
                auto ticks=*slider;ticks.subControls=SC_SliderTickmarks;
                QProxyStyle::drawComplexControl(c,&ticks,p,w);
            }
            p->restore();return;
        }
        QProxyStyle::drawComplexControl(c,o,p,w);
    }
};

class VioletPlugin final : public QStylePlugin {
    Q_OBJECT
    Q_PLUGIN_METADATA(IID "org.qt-project.Qt.QStyleFactoryInterface" FILE "violet.json")
public:
    QStyle *create(const QString &name) override {
        return name.compare("Violet",Qt::CaseInsensitive)==0 ? new Violet : nullptr;
    }
};
#include "violet.moc"
